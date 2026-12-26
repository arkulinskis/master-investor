"""Commit first, then see: every question whose answer stays on the server until the person has picked one.

    get_questions(kind)       the questions with their options and the picture before; never the answer
    commit(kind, id, pick)    records nothing; returns whether the pick was right, the answer, why, sources, picture after
Kinds: fund (quiz_fund), chart (quiz_charts, the calendar picks one a week), myth (quiz_myths), canada (quiz_canada).
"""
import datetime as dt

import anvil.server

from . import common as C
from . import quiz_canada, quiz_charts, quiz_fund, quiz_myths

BANKS = {"fund": quiz_fund.ITEMS, "chart": quiz_charts.ITEMS, "myth": quiz_myths.ITEMS, "canada": quiz_canada.ITEMS}
FIRST_MONDAY = dt.date(2026, 12, 21)  # the week of the first chart


def today():
    return dt.datetime.now(dt.timezone.utc).date()


def week_no(day=None):
    """Weeks since the first one (0, 1, 2, ...), changing every Monday (UTC)."""
    return max(0, ((day or today()) - FIRST_MONDAY).days // 7)


def find(kind, item_id):
    return next((x for x in BANKS.get(kind, []) if x["id"] == item_id), None)


def question(kind, x):
    return {"kind": kind, "id": x["id"], "q": x["q"], "options": list(x["options"]), "before": x.get("before"),
            "before_title": x.get("before_title", ""), "note": x.get("note", "")}


@anvil.server.callable
def get_questions(kind):
    if kind not in BANKS or kind == "chart":  # charts come one by one, through get_chart
        return C.fail("There are no questions here.")
    out = C.ok(items=[question(kind, x) for x in BANKS[kind]])
    if kind == "fund":
        out["sheet"] = dict(quiz_fund.SHEET, rows=[{"id": a, "section": b, "label": c, "value": d} for a, b, c, d in quiz_fund.SHEET["rows"]])
    if kind == "canada":
        q = quiz_canada
        out.update(checked=q.CHECKED, rows=[{"what": r[0], "tfsa": r[1], "rrsp": r[2], "fhsa": r[3], "pages": [q.PAGES[k] for k in r[4]]} for r in q.ROWS],
                   pages=[q.PAGES[k] for k in q.PAGES], tfsa={str(y): v for y, v in q.TFSA.items()})
    return out


@anvil.server.callable
def get_chart(chart_id=None):
    """This week's chart, or an earlier one by id. Coming charts are not listed: one a week is the point."""
    items, w = BANKS["chart"], week_no()
    now_x = items[w % len(items)]
    past = [items[(w - k) % len(items)] for k in range(1, min(w, len(items) - 1) + 1)]
    x = now_x
    if chart_id and chart_id != now_x["id"]:
        x = next((p for p in past if p["id"] == chart_id), None)
        if x is None:
            return C.fail("That chart isn't out yet, or it doesn't exist.")
    monday = FIRST_MONDAY + dt.timedelta(days=7 * w)
    return C.ok(item=question("chart", x), this_week=x is now_x, week_of=monday.isoformat(), total=len(items),
                next_on=(monday + dt.timedelta(days=7)).isoformat(), again=w >= len(items),
                past=[{"id": p["id"], "q": p["q"]} for p in past])


@anvil.server.callable
def commit(kind, item_id, pick):
    x = find(C.text(kind, 12), C.text(item_id, 40))
    if x is None:
        return C.fail("That question doesn't exist.")
    if not isinstance(pick, (int, float)) or isinstance(pick, bool) or int(pick) not in range(len(x["options"])):
        return C.fail("Pick one of the answers first.")
    pick = int(pick)
    return C.ok(pick=pick, right=x["right"], correct=pick == x["right"], right_text=x["options"][x["right"]], answer=x["answer"],
                why=x["why"], limits=x.get("limits", ""), sources=[dict(s) for s in x["sources"]], after=x.get("after"), after_title=x.get("after_title", ""))


@anvil.server.callable
def canada_room(first_year, year, contributed, withdrawn_before):
    """TFSA room by the general rule (the page shows the sum)."""
    try:
        a, b, c, d = int(first_year), int(year), float(contributed), float(withdrawn_before)
    except (TypeError, ValueError):
        return C.fail("Fill in every box with a number.")
    if not (1900 < a <= b) or c < 0 or d < 0 or max(c, d) > 1e9:
        return C.fail("Check the years and use amounts of 0 or more.")
    r = quiz_canada.tfsa_room(a, b, c, d)
    if r is None:
        return C.fail("The CRA has published limits for 2009 to %d." % max(quiz_canada.TFSA))
    return C.ok(limits=int(r["limits"]), room=r["room"], first=max(a, 2009), year=b)
