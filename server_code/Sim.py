"""The behaviour simulator (#sim): live through ten unnamed years of US market history, one decision a year, then see
what your own clicks cost against doing nothing.

How it is worked out (the page shows the same words):
  - Start with 10,000 and add 1,000 at the start of every later year. Nothing else goes in or out.
  - The plan is a stock share chosen at the start (the rest in 10-year Treasury bonds), put back to that split each year.
  - Each year one move: p keep the plan · h sell half of the stocks (into 3-month T-bills) · c everything in T-bills · s all in stocks.
  - value = (value + saving) x (1 + weighted return of the year). Dividends are in; fees, taxes and trading costs are not.
  - "Did nothing" is the same money on plan p every year.
  - What each click cost: V(j) = where you end if you follow your own moves for j years and the plan after that.
    cost of year j = V(j-1) - V(j). These add up exactly to the whole difference.
The server keeps no session: the page sends the moves so far and gets only what a person could know at that point.
Numbers: market_data.py (Damodaran). Words: sim_data.py. Finished runs of members are kept in the table sim_runs.
"""
import anvil.server
import anvil.tables as tables
from anvil.tables import app_tables

from . import Lifetime
from . import common as C
from . import market_data as M
from . import sim_data

START, SAVING, YEARS = 10000.0, 1000.0, 10
MOVES = {"p": "Kept the plan", "h": "Sold half the stocks", "c": "Moved everything to cash", "s": "Went all in on stocks"}
MOODS = {"w": "worried", "o": "calm", "e": "excited", "-": ""}
PLANS = (100, 80, 60, 40)
BY_ID = {e["id"]: e for e in sim_data.ERAS}
KEEP = 60  # finished runs kept per person; the oldest go first


def weights(move, stock_share):
    """(stocks, bonds, bills) for one year."""
    s = stock_share / 100.0
    if move == "h":
        return s / 2, 1 - s, s / 2
    if move == "c":
        return 0.0, 0.0, 1.0
    if move == "s":
        return 1.0, 0.0, 0.0
    return s, 1 - s, 0.0


def year_return(year, move, stock_share):
    st, bill, bond = M.DATA[year][0], M.DATA[year][1], M.DATA[year][2]
    a, b, c = weights(move, stock_share)
    return (a * st + b * bond + c * bill) / 100.0


def path(start_year, stock_share, moves):
    """Value now and after each year of `moves` (len(moves) + 1 numbers). Savings go in at the start of years 2, 3, ..."""
    v = START
    out = [v]
    for i, m in enumerate(moves):
        if i:
            v += SAVING
        v *= 1 + year_return(start_year + i, m, stock_share)
        out.append(v)
    return out


def click_costs(start_year, stock_share, moves):
    """What each year's move cost against the plan, at the end of the last year (negative = it helped)."""
    n = len(moves)
    ends = [path(start_year, stock_share, moves[:j] + "p" * (n - j))[-1] for j in range(n + 1)]
    return [ends[j] - ends[j + 1] for j in range(n)]


def _clean(era_id, plan, moves, moods):
    e = BY_ID.get(C.text(era_id, 4))
    if e is None:
        return None, "That decade doesn't exist."
    if plan not in PLANS:
        return None, "Pick one of the four plans."
    moves, moods = C.text(moves, 12), C.text(moods, 12)
    if len(moves) > YEARS or any(m not in MOVES for m in moves):
        return None, "Those moves don't fit this decade."
    if len(moods) != len(moves) or any(m not in MOODS for m in moods):
        return None, "Those moves don't fit this decade."
    return e, (int(plan), moves, moods)


def _round(xs):
    return [int(round(x)) for x in xs]


def build(e, plan, moves, moods):
    """Everything the page may know after these moves; the names and the tally only once all ten years are played."""
    n = len(moves)
    mine, still = path(e["start"], plan, moves), path(e["start"], plan, "p" * n)
    rows = []
    for i in range(n):
        d = M.DATA[e["start"] + i]
        rows.append({"n": i + 1, "move": moves[i], "move_text": MOVES[moves[i]], "mood": MOODS[moods[i]],
                     "stocks": d[0], "bonds": d[2], "bills": d[1], "me": int(round(mine[i + 1])),
                     "plan": int(round(still[i + 1])), "gap": int(round(mine[i + 1] - still[i + 1]))})
    out = {"era": e["id"], "label": e["label"], "hint": e["hint"], "plan": plan, "moves": moves, "moods": moods, "years": YEARS,
           "played": n, "me": _round(mine), "still": _round(still), "rows": rows, "done": n == YEARS,
           "paid_in": int(START + SAVING * max(0, n - 1))}
    if n < YEARS:
        out["news"] = list(e["news"][n])
        out["voice"] = e["voices"][n]
        return out
    out.update(_tally(e, plan, moves, moods, mine, still))
    return out


def _worst_fall(vals_ret):
    """Deepest fall of the investment itself, high to low at year ends (savings left out, or they would hide falls)."""
    v = peak = 1.0
    worst = 0.0
    for r in vals_ret:
        v *= 1 + r
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    return worst


def _tally(e, plan, moves, moods, mine, still):
    costs = click_costs(e["start"], plan, moves)
    years = [e["start"] + i for i in range(YEARS)]
    prices = 1.0
    for y in years:
        prices *= 1 + M.DATA[y][6] / 100.0
    clicks = [{"n": i + 1, "year": years[i], "move": moves[i], "move_text": MOVES[moves[i]], "mood": MOODS[moods[i]],
               "cost": int(round(costs[i])), "stocks": M.DATA[years[i]][0]} for i in range(YEARS) if moves[i] != "p"]
    by_mood = []
    for code in ("w", "o", "e"):
        ys = [years[i] for i in range(YEARS) if moods[i] == code]
        if ys:
            by_mood.append({"mood": MOODS[code], "years": len(ys), "avg": round(sum(M.DATA[y][0] for y in ys) / len(ys), 1),
                            "up": len([y for y in ys if M.DATA[y][0] > 0])})
    return {"name": e["name"], "after": e["after"], "sources": e["sources"], "first": years[0], "last": years[-1],
            "diff": int(round(mine[-1] - still[-1])), "clicks": clicks, "costs": _round(costs), "by_mood": by_mood,
            "prices": round(prices, 3), "me_real": int(round(mine[-1] / prices)), "still_real": int(round(still[-1] / prices)),
            "fall_me": round(100 * _worst_fall([year_return(years[i], moves[i], plan) for i in range(YEARS)]), 1),
            "fall_still": round(100 * _worst_fall([year_return(y, "p", plan) for y in years]), 1),
            "data": {"label": M.SOURCE, "url": M.SOURCE_URL}}


# A made-up player for the landing page and for guests: sells after each fall, comes back when it feels safe again.
EXAMPLE = {"era": "a", "plan": 80, "moves": "sppccppppc", "moods": "eowwwoooow"}


def example():
    d = build(BY_ID[EXAMPLE["era"]], EXAMPLE["plan"], EXAMPLE["moves"], EXAMPLE["moods"])
    d["example"] = True
    return d


def open_to(user, e):
    return bool(e["free"] or Lifetime.unlocked(user, was_free=True))


def _run_row(r):
    e = BY_ID.get(r["era"])
    if e is None:
        return None
    return {"id": r.get_id(), "era": e["id"], "label": e["label"], "name": e["name"], "plan": r["plan"], "moves": r["moves"],
            "moods": r["moods"], "me": r["final_me"], "still": r["final_still"], "diff": r["final_me"] - r["final_still"],
            "when": C.iso(r["created"])}


def runs_of(user, limit=KEEP):
    rows = app_tables.sim_runs.search(tables.order_by("created", ascending=False), user=user)
    return [x for x in (_run_row(r) for r in rows[:limit]) if x]


def last_run(user):
    """The newest finished run as a full picture (Today page), or None."""
    rows = app_tables.sim_runs.search(tables.order_by("created", ascending=False), user=user)
    for r in rows[:1]:
        e, rest = _clean(r["era"], r["plan"], r["moves"], r["moods"])
        if e is not None:
            return build(e, *rest)
    return None


@anvil.server.callable
def get_sim():
    """The start screen: the decades (no names), the example walk and the member's finished runs."""
    me = C.me()
    done = runs_of(me) if me else []
    seen = {r["era"] for r in done}
    eras = [{"id": e["id"], "label": e["label"], "hint": e["hint"], "free": e["free"], "open": open_to(me, e),
             "name": e["name"] if e["id"] in seen else ""} for e in sim_data.ERAS]
    return {"eras": eras, "example": example(), "runs": done, "signed_in": me is not None,
            "plans": list(PLANS), "start": int(START), "saving": int(SAVING)}


@anvil.server.callable
def sim_state(era_id, plan, moves, moods):
    """What is known after these moves: the past years and the next news; after ten years the whole story."""
    e, rest = _clean(era_id, plan, moves, moods)
    if e is None:
        return C.fail(str(rest))
    if not open_to(C.me(), e):
        return C.fail("This decade is part of lifetime access.")
    return C.ok(state=build(e, *rest))


@anvil.server.callable(require_user=True)
def sim_save(era_id, plan, moves, moods):
    """Keep a finished run. The values are worked out here, never taken from the page."""
    me = C.require_user()
    e, rest = _clean(era_id, plan, moves, moods)
    if e is None:
        return C.fail(str(rest))
    if not open_to(me, e):
        return C.fail("This decade is part of lifetime access.")
    plan, moves, moods = rest
    if len(moves) != YEARS:
        return C.fail("Finish the ten years first.")
    rows = list(app_tables.sim_runs.search(tables.order_by("created", ascending=False), user=me))
    if rows and (rows[0]["era"], rows[0]["plan"], rows[0]["moves"], rows[0]["moods"]) == (e["id"], plan, moves, moods):
        return C.ok(id=rows[0].get_id())  # the same run sent twice (a reload)
    for old in rows[KEEP - 1:]:
        old.delete()
    mine, still = path(e["start"], plan, moves), path(e["start"], plan, "p" * YEARS)
    row = app_tables.sim_runs.add_row(user=me, era=e["id"], plan=plan, moves=moves, moods=moods, created=C.now(),
                                      final_me=int(round(mine[-1])), final_still=int(round(still[-1])))
    return C.ok(id=row.get_id())


@anvil.server.callable(require_user=True)
def sim_delete(run_id):
    me = C.require_user()
    row = C.row_by_id(app_tables.sim_runs, run_id)
    if row is None or row["user"] != me:
        return C.fail("That run is already gone.")
    row.delete()
    return C.ok()
