"""Three small things: the club course (#club), the wording review an admin can record, and myth pages people can share.

Wording review: get_review() answers with nothing until an admin has typed in who reviewed the education-only wording and
when. Never fill it in from code, demo data or tests against a live database: it must name a real person and a real day.
Myth pages: /myths (all claims) and /myths/<id> (one claim, three links to commit). The finding is on /myths/<id>/answer
only, so nobody reads it by accident, and no JavaScript is needed.
"""
import datetime as dt

import anvil.server

from . import Curriculum, Lifetime
from . import LessonPages as P
from . import club_data, quiz_myths, seo_routes
from . import common as C

REVIEW_KEY = "wording_review"


# ---------------------------------------------------------------- the club course
@anvil.server.callable
def get_club():
    ix = Curriculum.index()
    unlocked = Lifetime.unlocked(C.me(), was_free=True)
    weeks = []
    for w in club_data.WEEKS:
        may = unlocked or w["n"] in club_data.FREE_WEEKS
        weeks.append({"n": w["n"], "title": w["title"], "goal": w["goal"], "question": w["question"], "task": w["task"], "open": may,
                      "read": [{"label": ix["lessons"][i]["title"], "url": "#lesson/" + i, "minutes": ix["lessons"][i]["minutes"]} for i in w["read"]],
                      "app": [{"label": a, "url": b} for a, b in w["app"]],
                      "agenda": [{"min": a, "text": b} for a, b in w["agenda"]],
                      "desk": [{"label": a, "url": b} for a, b in w["desk"]],
                      "leader": list(w["leader"]) if may else [], "handout": list(w["handout"]) if may else [],
                      "locked_note": "" if may else "%d leader notes and a one-page handout for this week are part of lifetime access." % len(w["leader"])})
    return {"weeks": weeks, "rules": list(club_data.RULES), "unlocked": unlocked}


# ---------------------------------------------------------------- who reviewed the wording (empty until it happened)
def review():
    v = C.get_setting(REVIEW_KEY) or {}
    if v.get("name") and v.get("date"):
        return {"name": v["name"], "role": v.get("role") or "", "date": v["date"]}
    return None


@anvil.server.callable
def get_review():
    return {"review": review()}


@anvil.server.callable(require_user=True)
def admin_review():
    C.require_admin()
    v = C.get_setting(REVIEW_KEY) or {}
    return {"name": v.get("name") or "", "role": v.get("role") or "", "date": v.get("date") or "", "shown": review() is not None}


@anvil.server.callable(require_user=True)
def admin_review_save(name, role, date):
    """Save the reviewer, or clear everything when name and date are both empty."""
    C.require_admin()
    name, role, date = C.text(name, 80), C.text(role, 120), C.text(date, 10)
    if not name and not date:
        C.set_setting(REVIEW_KEY, {})
        return C.ok(shown=False)
    if len(name) < 3 or not date:
        return C.fail("Fill in both the reviewer's name and the date, or clear both.")
    try:
        day = dt.date.fromisoformat(date)
    except ValueError:
        return C.fail("Write the date as year-month-day, for example 2027-01-31.")
    if day > C.now().date():
        return C.fail("That date is in the future. Record the review after it has happened.")
    C.set_setting(REVIEW_KEY, {"name": name, "role": role, "date": day.isoformat()})
    return C.ok(shown=True)


# ---------------------------------------------------------------- myth pages
CSS = """<style>.my-q{font:600 clamp(1.5rem,4vw,2rem)/1.2 "Newsreader",Georgia,serif;margin:0 0 18px}.my-v{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}
.my-v a{border:1px solid var(--line);border-radius:5px;padding:12px 18px;font-weight:600;text-decoration:none;color:var(--ink)}.my-v a:hover{border-color:var(--brand)}
.my-r{border-left:4px solid var(--accent);padding:2px 0 2px 18px;margin:22px 0;font-size:1.15rem}</style>"""


def _e(s):
    return P._esc(s)


def _ld(o, path, name):
    return P._ld({"@context": "https://schema.org", "@type": "WebPage", "name": name, "url": o + path, "isAccessibleForFree": True, "inLanguage": "en"})


def myths_html(o):
    rows = "".join('<li><span class="n">%d</span><div><a href="%s/myths/%s">%s</a></div></li>' % (i + 1, _e(o), m["id"], _e(m["q"])) for i, m in enumerate(quiz_myths.ITEMS))
    body = ('<h1>Investing beliefs, tested</h1><p class="lead">%d common beliefs, each tested on data or a named study. Say what you think first, then see.</p>'
            '<section class="track"><ol>%s</ol></section>' % (len(quiz_myths.ITEMS), rows))
    return P._page(o, "Investing beliefs, tested with data | Master Investor", "Common beliefs about stocks, bonds, gold, homes and cash, tested on data with sources. Commit first, then see.",
                   "/myths", _ld(o, "/myths", "Investing beliefs, tested"), body)


def myth_html(o, myth_id, answer=False, pick=None):
    m = next((x for x in quiz_myths.ITEMS if x["id"] == myth_id), None)
    if m is None:
        return None
    base = "%s/myths/%s" % (o, m["id"])
    crumbs = '<nav class="crumbs" aria-label="Breadcrumb"><a href="%s/myths">Beliefs, tested</a></nav>' % _e(o)
    if not answer:
        links = "".join('<a href="%s/answer?pick=%d" rel="nofollow">%s</a>' % (_e(base), i, _e(t)) for i, t in enumerate(m["options"]))
        body = '%s%s<h1 class="my-q">&ldquo;%s&rdquo;</h1><p class="lead">Does it hold up? Decide first.</p><div class="my-v">%s</div>' % (CSS, crumbs, _e(m["q"]), links)
        return P._page(o, "True or not? %s | Master Investor" % m["q"], "Does this belief hold up? Decide first, then see it tested with data and sources.", "/myths/" + m["id"], _ld(o, "/myths/" + m["id"], m["q"]), body)
    said = ""
    if pick in range(len(m["options"])):
        said = '<p>You said: %s.</p>' % _e(m["options"][pick].lower())
    src = "".join('<li><a href="%s" rel="noopener">%s</a></li>' % (_e(s["url"]), _e(s["label"])) for s in m["sources"])
    body = """%s%s<h1 class="my-q">&ldquo;%s&rdquo;</h1>%s<div class="my-r"><p><strong>%s.</strong> %s</p></div>
<p>%s</p><h2>What this test can't show</h2><p>%s</p><h2>Sources</h2><ul class="links">%s</ul>
<a class="cta" href="%s/#myths/%s">See the chart in the app</a>""" % (
        CSS, crumbs, _e(m["q"]), said, _e(m["options"][m["right"]]), _e(m["answer"]), _e(m["why"]), _e(m["limits"]), src, _e(o), m["id"])
    return P._page(o, "%s Tested with data | Master Investor" % m["q"], m["answer"][:300], "/myths/%s/answer" % m["id"], _ld(o, "/myths/%s/answer" % m["id"], m["q"]), body)


ROUTE = getattr(anvil.server, "route", None)
if ROUTE:
    @ROUTE("/myths")
    def myths_index(**params):
        return P._respond(200, myths_html(seo_routes.origin()))

    @ROUTE("/myths/:myth_id")
    def myth_page(myth_id="", **params):
        o = seo_routes.origin()
        page = myth_html(o, str(myth_id or "")[:40])
        return P._respond(200, page) if page else P._respond(404, P.not_found_html(o))

    @ROUTE("/myths/:myth_id/answer")
    def myth_answer(myth_id="", pick="", **params):
        o = seo_routes.origin()
        page = myth_html(o, str(myth_id or "")[:40], True, int(pick) if str(pick) in ("0", "1", "2") else None)
        return P._respond(200, page) if page else P._respond(404, P.not_found_html(o))
