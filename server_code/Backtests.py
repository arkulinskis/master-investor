"""Spot the bad backtest (#backtests): eight tests of a trading idea. In seven the flaw is really in the code that made the
chart; one is clean. The learner sees the chart, its numbers and the code, commits to an answer, and then gets the
corrected code, run on the same data.

The code on the page IS the code that runs: `bad` and `good` below are strings, executed once per server process by
_run() with TOOLS in front. Nothing typed by a visitor is ever executed. Data: a seeded random generator (the seed is in
the code), or for "dates" the yearly record in market_data.py.
"""
import random

import anvil.server

from . import Lifetime
from . import common as C
from . import market_data as M

FLAWS = ["It uses information from the future", "The losers are missing", "It is the best of many tries on the same data",
         "Trading costs are left out", "The dates were picked", "The returns are put together wrongly", "Nothing is wrong with this test"]

TOOLS = '''def make_prices(seed, days, drift, swing, pull=0.0):
    """Invented daily prices. pull < 0: a rise is slightly more often followed by a fall."""
    rng = random.Random(seed)
    p, last = [100.0], 0.0
    for _ in range(days):
        move = drift + pull * last + rng.gauss(0, swing)
        p.append(p[-1] * (1 + move))
        last = move
    return p
'''

CASES: list = [
    {"id": "average", "free": True, "title": "The trend follower", "flaw": 0, "unit": "days",
     "claim": "Own the share on days when it closes above its 100-day average, sit in cash on the others. Eight years of daily data.",
     "bad": '''p = make_prices(seed=11, days=2100, drift=0.0002, swing=0.011)
value = [100.0]
for t in range(100, 2101):
    average = sum(p[t - 99 : t + 1]) / 100
    own = p[t] > average
    move = p[t] / p[t - 1] - 1
    value.append(value[-1] * (1 + move if own else 1))
''',
     "good": '''p = make_prices(seed=11, days=2100, drift=0.0002, swing=0.011)
value = [100.0]
for t in range(100, 2101):
    average = sum(p[t - 100 : t]) / 100
    own = p[t - 1] > average
    move = p[t] / p[t - 1] - 1
    value.append(value[-1] * (1 + move if own else 1))
''',
     "why": "The rule looks at today's close to decide whether to own the share during today. You only know the close when the day is over, so the test skips many bad days it could not have skipped.",
     "fix": "Decide with yesterday's close, then take today's move. One index in the code changes, and the magic is gone.",
     "ask": "At the moment of the trade, was every number in the rule already known?"},

    {"id": "dates", "free": True, "title": "The patient investor", "flaw": 4, "unit": "years",
     "claim": "Just hold US stocks, dividends included. This chart is real history.",
     "bad": '''first, last = 2009, 2021
value = [100.0]
for year in range(first, last + 1):
    value.append(value[-1] * (1 + STOCKS[year] / 100))
''',
     "good": '''length = 2021 - 2009 + 1
runs = []
for first in range(1928, 2025 - length + 2):
    run = [100.0]
    for year in range(first, first + length):
        run.append(run[-1] * (1 + STOCKS[year] / 100))
    runs.append(run)
runs.sort(key=lambda run: run[-1])
value = runs[len(runs) // 2]   # the middle one of all 13-year stretches
''',
     "why": "Every number is true. But the test starts right after a crash and stops just before the next bad year, and nothing on the chart says so.",
     "fix": "Take every stretch of the same length since 1928 and show the middle one. It is still a good result, and a much more ordinary one.",
     "ask": "Why does it start there and stop there? What does the same idea do over every other period?"},

    {"id": "flips", "free": True, "title": "The quick bounce", "flaw": 3, "unit": "days",
     "claim": "Prices that fell today tend to bounce tomorrow. Buy after every down day, sell after every up day. The effect in this data is real.",
     "bad": '''p = make_prices(seed=4, days=2000, drift=0.0001, swing=0.010, pull=-0.08)
value, own = [100.0], False
for t in range(2, 2001):
    want = p[t - 1] < p[t - 2]
    own = want
    move = p[t] / p[t - 1] - 1
    value.append(value[-1] * (1 + move if own else 1))
''',
     "good": '''p = make_prices(seed=4, days=2000, drift=0.0001, swing=0.010, pull=-0.08)
value, own = [100.0], False
for t in range(2, 2001):
    want = p[t - 1] < p[t - 2]
    cost = 0.001 if want != own else 0
    own = want
    move = p[t] / p[t - 1] - 1
    value.append(value[-1] * (1 + move if own else 1) * (1 - cost))
''',
     "why": "The rule changes its mind about every second day, close to a thousand trades. The test never charges for one.",
     "fix": "Charge 0.10% for each purchase and each sale (spread plus commission, a modest assumption for a private person). The effect is real and too small to pay for itself.",
     "ask": "How many trades, and what does one cost me, spread included?"},

    {"id": "survivors", "free": True, "title": "The solid sixty", "flaw": 1, "unit": "months",
     "claim": "An equal amount in every company on today's list, held for ten years.",
     "bad": '''rng = random.Random(21)
companies = []
for _ in range(100):
    p = [100.0]
    for month in range(120):
        gone = p[-1] < 30            # taken off the exchange: the price stops there
        p.append(p[-1] if gone else p[-1] * (1 + rng.gauss(0.004, 0.09)))
    companies.append(p)
todays_list = [p for p in companies if p[-1] >= 30]
value = [sum(p[m] for p in todays_list) / len(todays_list) for m in range(121)]
''',
     "good": '''rng = random.Random(21)
companies = []
for _ in range(100):
    p = [100.0]
    for month in range(120):
        gone = p[-1] < 30            # taken off the exchange: the price stops there
        p.append(p[-1] if gone else p[-1] * (1 + rng.gauss(0.004, 0.09)))
    companies.append(p)
value = [sum(p[m] for p in companies) / len(companies) for m in range(121)]
''',
     "why": "Today's list has only the companies that made it. Ten years ago nobody knew which ones would disappear, and an investor would have owned those too.",
     "fix": "Use the list as it was on the first day, all 100 companies, including the ones that later vanished.",
     "ask": "Does the data include companies and funds that no longer exist?"},

    {"id": "tuned", "free": False, "title": "The perfect setting", "flaw": 2, "unit": "days",
     "claim": "Own the share while its 7-to-45-day average is above its 50-to-200-day average. The settings were chosen with care.",
     "bad": '''p = make_prices(seed=38, days=2400, drift=0.0, swing=0.012)

def run(short, long, first, last):
    v = [100.0]
    for t in range(first, last):
        a = sum(p[t - short : t]) / short
        b = sum(p[t - long : t]) / long
        v.append(v[-1] * (p[t] / p[t - 1] if a > b else 1))
    return v

settings = [(s, l) for s in range(7, 46, 2) for l in range(50, 201, 10)]
best = max(settings, key=lambda x: run(x[0], x[1], 200, 1300)[-1])
value = run(best[0], best[1], 200, 1300)
''',
     "good": '''p = make_prices(seed=38, days=2400, drift=0.0, swing=0.012)

def run(short, long, first, last):
    v = [100.0]
    for t in range(first, last):
        a = sum(p[t - short : t]) / short
        b = sum(p[t - long : t]) / long
        v.append(v[-1] * (p[t] / p[t - 1] if a > b else 1))
    return v

settings = [(s, l) for s in range(7, 46, 2) for l in range(50, 201, 10)]
best = max(settings, key=lambda x: run(x[0], x[1], 200, 1300)[-1])
value = run(best[0], best[1], 1300, 2400)   # the days it had never seen
''',
     "why": "The prices are pure chance: there is nothing to find. The code tries 320 settings and shows the one that happened to fit. The best of 320 coin flippers looks gifted.",
     "fix": "Choose the setting on one part of the data, then judge it only on days it has never seen.",
     "ask": "How many versions were tried, and what did the chosen one do on data nobody had looked at?"},

    {"id": "cheap", "free": False, "title": "Buy it when it's cheap", "flaw": 0, "unit": "days",
     "claim": "Own the share whenever it is below its average price, sit in cash when it is above. Decided with yesterday's price.",
     "bad": '''p = make_prices(seed=14, days=2000, drift=0.0, swing=0.011)
usual = sum(p) / len(p)
value = [100.0]
for t in range(1, 2001):
    own = p[t - 1] < usual
    value.append(value[-1] * (p[t] / p[t - 1] if own else 1))
''',
     "good": '''p = make_prices(seed=14, days=2000, drift=0.0, swing=0.011)
value = [100.0]
for t in range(1, 2001):
    usual = sum(p[:t]) / t
    own = p[t - 1] < usual
    value.append(value[-1] * (p[t] / p[t - 1] if own else 1))
''',
     "why": "The trade uses yesterday's price, which looks careful. But the average is taken over all eight years, including the years still to come. On the first day the rule already knows what \"cheap\" will turn out to mean.",
     "fix": "Use the average of the days so far. The same trap hides in scaling, normalising and filling gaps with whole-sample numbers.",
     "ask": "Was any average, scale or ranking worked out over the whole period?"},

    {"id": "triple", "free": False, "title": "Three times the market", "flaw": 5, "unit": "days",
     "claim": "The market gained a little on an average day. Hold it three times over with borrowed money, reset every day, and triple the result.",
     "bad": '''p = make_prices(seed=19, days=2000, drift=0.0004, swing=0.016)
moves = [p[t] / p[t - 1] - 1 for t in range(1, 2001)]
value, total = [100.0], 0.0
for move in moves:
    total += 3 * move
    value.append(100 * (1 + total))
''',
     "good": '''p = make_prices(seed=19, days=2000, drift=0.0004, swing=0.016)
moves = [p[t] / p[t - 1] - 1 for t in range(1, 2001)]
value = [100.0]
for move in moves:
    value.append(value[-1] * (1 + 3 * move))
''',
     "why": "The code adds daily percentages. Money multiplies: after a fall of 10% you need 11.1% to get back, and at three times the size the falls bite much harder than the rises heal. Borrowing costs are missing as well.",
     "fix": "Multiply the days instead of adding them. The average day is the same, the result is not.",
     "ask": "Are returns compounded, and does the curve show what one real account would have held?"},

    {"id": "clean", "free": False, "title": "The dull one", "flaw": 6, "unit": "days",
     "claim": "Own the share while yesterday's price was above its 100-day average. Costs charged. The setting was fixed before the data was opened.",
     "bad": '''p = make_prices(seed=23, days=2100, drift=0.0003, swing=0.010)
value, own, trades = [100.0], False, 0
for t in range(100, 2101):
    want = p[t - 1] > sum(p[t - 100 : t]) / 100
    cost = 0.001 if want != own else 0
    own = want
    value.append(value[-1] * (p[t] / p[t - 1] if own else 1) * (1 - cost))
''',
     "good": '''p = make_prices(seed=23, days=2100, drift=0.0003, swing=0.010)
start = p[99]
value = [p[t] / start * 100 for t in range(99, 2101)]   # for comparison: simply holding the share
''',
     "why": "Known prices only, costs included, one setting, compounding right. The result is modest, and that is what an honest test usually looks like.",
     "fix": "Nothing to repair. What is missing is the comparison: simply holding the same share is the dashed line. One share and eight years also prove very little.",
     "ask": "Better than what? Every test needs the plain alternative beside it."},
]
BY_ID: dict = {c["id"]: c for c in CASES}
PER_YEAR = {"days": 250, "months": 12, "years": 1}
_done: dict = {}


def _run(code):
    ns = {"random": random, "STOCKS": M.col("stocks")}
    exec(compile(TOOLS + "\n" + code, "<case>", "exec"), ns)  # our own strings above, never a visitor's
    return ns["value"]


def stats(value, unit):
    years = (len(value) - 1) / float(PER_YEAR[unit])
    peak, worst = value[0], 0.0
    for v in value:
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    end = value[-1] / value[0]
    return {"end": round(100 * end), "per_year": round(100 * (end ** (1 / years) - 1), 1) if end > 0 else -100.0,
            "worst": round(100 * worst, 1), "years": round(years, 1)}


def _points(value, unit):
    """At most 240 points for the chart; x = years since the start."""
    step = max(1, len(value) // 240)
    keep = list(range(0, len(value), step))
    if keep[-1] != len(value) - 1:
        keep.append(len(value) - 1)
    return [[round(i / float(PER_YEAR[unit]), 3), round(value[i], 2)] for i in keep]


def result(case):
    if case["id"] not in _done:
        out = {}
        for k in ("bad", "good"):
            v = _run(case[k])
            out[k] = {"stats": stats(v, case["unit"]), "points": _points(v, case["unit"])}
        _done[case["id"]] = out
    return _done[case["id"]]


def _open(case):
    return bool(case["free"] or Lifetime.unlocked(C.me(), was_free=True))


@anvil.server.callable
def get_backtests():
    return {"cases": [{"id": c["id"], "title": c["title"], "free": c["free"], "open": _open(c), "n": i + 1}
                      for i, c in enumerate(CASES)]}


@anvil.server.callable
def get_backtest(case_id):
    c = BY_ID.get(C.text(case_id, 20))
    if c is None:
        return C.fail("That case doesn't exist.")
    if not _open(c):
        return C.fail("This case is part of lifetime access.")
    r = result(c)["bad"]
    return C.ok(id=c["id"], title=c["title"], claim=c["claim"], code=c["bad"], tools=TOOLS if "make_prices" in c["bad"] else "",
                stats=r["stats"], points=r["points"], options=list(FLAWS), real=c["id"] == "dates")


@anvil.server.callable
def commit_backtest(case_id, pick):
    c = BY_ID.get(C.text(case_id, 20))
    if c is None:
        return C.fail("That case doesn't exist.")
    if not _open(c):
        return C.fail("This case is part of lifetime access.")
    if not isinstance(pick, (int, float)) or isinstance(pick, bool) or int(pick) not in range(len(FLAWS)):
        return C.fail("Pick one of the answers first.")
    r = result(c)["good"]
    old = [x.strip() for x in c["bad"].splitlines()]
    lines = [{"t": x, "new": bool(x.strip()) and x.strip() not in old} for x in c["good"].splitlines()]
    return C.ok(pick=int(pick), right=c["flaw"], correct=int(pick) == c["flaw"], right_text=FLAWS[c["flaw"]], why=c["why"], fix=c["fix"],
                ask=c["ask"], good=lines, stats=r["stats"], points=r["points"], clean=c["id"] == "clean")
