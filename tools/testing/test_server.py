"""Server tests against the strict mock of Anvil (tools/testing/mock).

    python tools/testing/test_server.py          -> prints ALL OK, or the first failure

call(name, ...) runs a server function the way the browser does: by name, with require_user enforced,
and the reply must be JSON (a datetime or a row in a reply fails here, like it would break the page).
Add tests for every new server function: the happy path, bad input, and someone who isn't allowed.
"""
import datetime as dt
import importlib
import json
import os
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
_tmp = pathlib.Path(tempfile.mkdtemp())
shutil.copytree(PROJECT / "server_code", _tmp / "app")
(_tmp / "app" / "__init__.py").write_text("")
os.environ["ANVIL_APP_YAML"] = str(PROJECT / "anvil.yaml")  # the mock's tables follow the app's own schema
sys.path[:0] = [str(HERE / "mock"), str(_tmp)]
import anvil.server  # noqa: E402
import anvil.users  # noqa: E402
import anvil.secrets  # noqa: E402
anvil.secrets.SECRETS["admin_emails"] = "admin@example.com"  # the App Secret, faked
from anvil.tables import app_tables as T  # noqa: E402

M = {p.stem: importlib.import_module("app." + p.stem) for p in sorted((PROJECT / "server_code").glob("*.py"))}
now = dt.datetime.now(dt.timezone.utc)


def call(name, *args):
    r = anvil.server.call(name, *args)
    json.dumps(r)  # strict: must be JSON-able
    return r


def as_user(row):
    anvil.users.CURRENT[0] = row
    anvil.server.session.use(row.get_id() if row is not None else None)


def denied(name, *args):
    try:
        call(name, *args)
    except anvil.server.PermissionDenied:
        return True
    return False


def ok(r, msg=""):
    assert isinstance(r, dict) and r.get("ok"), (msg, r)
    return r


def bad(r, msg=""):
    assert isinstance(r, dict) and r.get("ok") is False and r.get("error"), (msg, r)
    return r


def person(email, name=None, **kw):
    return T.users.add_row(email=email, enabled=True, signed_up=now, display_name=name, **kw)


# ---------------------------------------------------------------------------------- accounts
admin = person("admin@example.com", "The Admin")
ana = person("ana@example.com", "Ana")
bob = person("bob@example.com")

as_user(None)
assert call("get_me") is None
assert denied("update_profile", "X")
as_user(admin)
assert call("get_me")["is_admin"] is True, "ADMIN_EMAILS become admins on first sign-in"
as_user(ana)
me = call("get_me")
assert me["name"] == "Ana" and me["is_admin"] is False
assert ana["last_seen"] is not None
as_user(bob)
assert call("get_me")["name"] == "Member", "a name is never built from the email address"
bad(call("update_profile", " x "))
assert ok(call("update_profile", "  Bob   Stone "))["me"]["name"] == "Bob Stone"

# ---------------------------------------------------------------------------------- feedback
as_user(None)
bad(call("submit_feedback", "bug", "hi"))
ok(call("submit_feedback", "bug", "The button is broken", "guest@example.com", {"page": "#home", "evil": "x" * 9999}))
fb = T.feedback.search()[0]
assert fb["name"] == "Guest" and fb["email"] == "guest@example.com" and "evil" not in fb["context"] and fb["status"] == "new"
for i in range(4):
    ok(call("submit_feedback", "idea", "Idea number %d" % i))
bad(call("submit_feedback", "idea", "One too many this hour"), "rate limit")
as_user(ana)
ok(call("submit_feedback", "nonsense-kind", "Signed-in feedback"))
assert T.feedback.get(message="Signed-in feedback")["kind"] == "other"
assert denied("list_feedback")
as_user(admin)
lst = call("list_feedback")
assert lst["counts"]["new"] == 6 and len(lst["items"]) == 6
fid = lst["items"][0]["id"]
ok(call("set_feedback_status", fid, "done", "Fixed it"))
assert call("list_feedback", "done")["items"][0]["note"] == "Fixed it"
bad(call("set_feedback_status", fid, "weird"))
bad(call("set_feedback_status", "nope", "done"))
ok(call("delete_feedback", fid))
assert len(call("list_feedback")["items"]) == 5

# ---------------------------------------------------------------------------------- admin
as_user(ana)
for fn, args in [("admin_overview", ()), ("list_users", ()), ("set_admin", (bob.get_id(), True)), ("demo_load", ()), ("demo_remove", ())]:
    assert denied(fn, *args), fn
as_user(admin)
ov = call("admin_overview")
assert ov["users"] == 3 and ov["admins"] == 1 and ov["feedback_new"] == 5 and ov["lessons_done"] == 0
assert len(call("list_users")["users"]) == 3 and len(call("list_users", "bob")["users"]) == 1
ok(call("set_admin", bob.get_id(), True))
assert bob["is_admin"] is True
bad(call("set_admin", admin.get_id(), False), "can't remove your own admin")
ok(call("set_enabled", bob.get_id(), False))
assert bob["enabled"] is False
bad(call("set_enabled", admin.get_id(), False))
ok(call("set_enabled", bob.get_id(), True))
ok(call("set_admin", bob.get_id(), False))
assert bob["is_admin"] is False

# ---------------------------------------------------------------------------------- curriculum (public)
as_user(None)
learn = call("get_learn")
assert M["DemoData"].state() == "loaded", "demo learners load on the first visit"
assert learn["totals"]["tracks"] == 11 and learn["totals"]["lessons"] >= 67 and learn["totals"]["cards"] >= 600, learn["totals"]
assert len(learn["samples"]) == 3 and all(c["q"] and c["a"] for c in learn["samples"])
assert learn["next"] is None and all(t["done"] == 0 for t in learn["tracks"])
ix = M["Curriculum"].index()
assert len(set(ix["order"])) == len(ix["order"]), "lesson ids are unique"
tr = ok(call("get_track", "valuation"))
assert tr["lessons"][0]["id"] == "price-vs-value" and tr["prev_track"]["id"] == "statements" and tr["next_track"]["id"] == "instruments"
bad(call("get_track", "nope"))
les = ok(call("get_lesson", "dcf"))
assert les["lesson"]["calc"] == "dcf" and les["cards"] and les["cards"][0]["id"] == "dcf~1" and les["lesson"]["done"] is False
assert les["prev"]["id"] == "multiples" and les["next"]["id"] == "discount-rates"
assert ok(call("get_lesson", ix["order"][0]))["prev"] is None and ok(call("get_lesson", ix["order"][-1]))["next"] is None
bad(call("get_lesson", "../etc"))
etf = ok(call("get_lesson", "etfs-index-investing"))["lesson"]
assert etf["track"] == "practical" and etf["example"] and etf["example2"]["title"].startswith("Worked example"), "second worked example"
assert ok(call("get_lesson", "dcf"))["lesson"]["example2"] is None, "lessons without example2 send None"
assert ok(call("get_lesson", "capstone-case"))["lesson"]["track"] == "deepdives"
hits = call("search_lessons", "discounted cash flow")["results"]
assert hits and hits[0]["id"] in ("dcf", "reverse-dcf", "discount-rates"), [h["id"] for h in hits[:3]]
assert call("search_lessons", "zzqqxx")["results"] == [] and call("search_lessons", " ")["results"] == []
gl = call("get_glossary")["terms"]
assert len(gl) > 150 and len({t["term"].lower() for t in gl}) == len(gl), "glossary has no duplicates"
assert [t["term"].lower() for t in gl] == sorted(t["term"].lower() for t in gl)
lib = call("get_library")
assert len(lib["sources"]) >= 20 and len(lib["repos"]) >= 20 and len(lib["books"]) >= 10

# ---------------------------------------------------------------------------------- practice decks
pr = call("get_practice")
assert pr["signed_in"] is False and pr["total"] == learn["totals"]["cards"] and len(pr["levels"]) == 4
bad(call("get_deck", "due"), "guests have no schedule")
bad(call("get_deck", "saved"))
assert len(ok(call("get_deck", "mixed"))["cards"]) == 20
assert all(c["level"] == "Pro" for c in ok(call("get_deck", "level", "Pro"))["cards"])
bad(call("get_deck", "level", "Wizard"))
assert all(c["track"] == "quant" for c in ok(call("get_deck", "track", "quant"))["cards"])
bad(call("get_deck", "track", "nope"))
assert [c["id"] for c in ok(call("get_deck", "lesson", "dcf"))["cards"]] == [c["id"] for c in les["cards"]]
pl = ok(call("get_deck", "placement"))["cards"]
assert len(pl) == 12 and [c["level"] for c in pl] == ["Beginner"] * 3 + ["Intermediate"] * 3 + ["Advanced"] * 3 + ["Pro"] * 3
bad(call("get_deck", "weird"))
assert ok(call("placement_advice", {"Beginner": 3, "Intermediate": 1}))["level"] == "Intermediate"
assert ok(call("placement_advice", {}))["track"]["id"] == "foundations"
assert ok(call("placement_advice", {"Beginner": 3, "Intermediate": 3, "Advanced": 2, "Pro": 2}))["level"] == "Pro"
bad(call("placement_advice", "nope"))

# ---------------------------------------------------------------------------------- study progress (members)
for fn, args in [("mark_lesson", ("dcf",)), ("save_lesson", ("dcf",)), ("review_card", ("dcf~1", True)), ("get_home", ()), ("reset_progress", ())]:
    assert denied(fn, *args), fn
as_user(ana)
assert call("get_learn")["next"]["id"] == ix["order"][0], "a new member starts at the first lesson"
call("get_lesson", "compounding")  # opening a lesson remembers it
assert call("get_learn")["next"]["id"] == "compounding"
r = ok(call("mark_lesson", "compounding", True))
assert r["done"] and r["track_done"] is False and r["streak"] == 1
assert call("get_learn")["next"]["id"] == "risk-and-return", "after a finished lesson comes the next one"
bad(call("mark_lesson", "nope"))
ok(call("save_lesson", "dcf", True))
assert ok(call("get_lesson", "compounding"))["lesson"]["done"] is True
assert call("get_track", "foundations")["track"]["done"] == 1
home = call("get_home")
assert home["stats"]["lessons_done"] == 1 and home["fresh"] == len(ix["lessons"]["compounding"]["cards"]) and home["due"] == 0
assert home["saved"][0]["id"] == "dcf" and home["streak"] == 1 and home["week"][-1]["today"] and home["week"][-1]["lessons"] == 1
due = ok(call("get_deck", "due"))["cards"]
assert due and all(c["lesson"] == "compounding" for c in due), "new cards come from finished lessons"
assert ok(call("get_deck", "saved"))["cards"] and all(c["lesson"] == "dcf" for c in ok(call("get_deck", "saved"))["cards"])
r1 = ok(call("review_card", "compounding~1", True))
assert r1["box"] == 2 and not r1["mastered"]
r2 = ok(call("review_card", "compounding~2", False))
assert r2["box"] == 1
bad(call("review_card", "nope~1", True))
row = T.card_reviews.get(user=ana, card="compounding~2")
row["due"] = now - dt.timedelta(minutes=1)
due = ok(call("get_deck", "due"))["cards"]
assert due[0]["id"] == "compounding~2", "cards due come first"
assert "compounding~1" not in [c["id"] for c in due], "a known card waits for its interval"
for _ in range(4):
    last = ok(call("review_card", "compounding~1", True))
assert last["box"] == 5 and last["mastered"], "box 5 = mastered"
assert call("get_home")["stats"]["mastered"] == 1 and call("get_practice")["mastered"] == 1
assert ok(call("get_lesson", "compounding"))["cards"][0]["box"] == 5
as_user(bob)
assert call("get_home")["stats"]["lessons_done"] == 0, "progress is private to each member"
assert T.card_reviews.get(user=bob, card="compounding~1") is None
as_user(ana)
ok(call("mark_lesson", "compounding", False))
assert call("get_home")["stats"]["lessons_done"] == 0
ok(call("reset_progress"))
assert not T.card_reviews.search(user=ana) and not T.lesson_progress.search(user=ana) and not T.study_days.search(user=ana)

# ---------------------------------------------------------------------------------- demo data
as_user(admin)
ov = call("admin_overview")
assert ov["lessons_done"] > 0 and ov["reviews"] > 0 and ov["top"] and ov["top"][0]["count"] == len(M["DemoData"].DEMO_USERS)
ok(call("demo_remove"))
assert M["DemoData"].state() == "removed" and not T.users.search(is_demo=True) and not T.card_reviews.search(is_demo=True)
as_user(None)
call("get_learn")
assert M["DemoData"].state() == "removed", "removed demo data doesn't come back by itself"
as_user(admin)
ok(call("demo_load"))
n_rows = len(T.lesson_progress.search(is_demo=True))
ok(call("demo_load"))
assert len(T.lesson_progress.search(is_demo=True)) == n_rows > 0, "reloading replaces the demo instead of doubling it"

# ---------------------------------------------------------------------------------- Privacy & Terms
if "legal_server" in M:
    as_user(ana)
    st = call("legal_state")
    assert st["signedIn"] and st["accepted_version"] is None
    ok(call("legal_accept", st["version"], "signup"))
    assert ana["legal_source"] == "signup" and call("legal_state")["accepted_version"] == st["version"]

# ---------------------------------------------------------------------------------- schema check (App Board): names only, never data
r = anvil.server.ENDPOINTS["/schema-check"](tables="users, lesson_progress,no_such_table")
json.dumps(r)
assert "email" in r["tables"]["users"] and "lesson" in r["tables"]["lesson_progress"] and r["tables"]["no_such_table"] is None, r

# ---------------------------------------------------------------------------------- every callable is covered by a permission check
# A callable that changes data without require_user / a C.require_* check is a security hole. List the public ones here.
PUBLIC = {"log_client_error", "get_me", "session_ping", "submit_feedback", "legal_state", "legal_accept",
          "get_learn", "get_track", "get_lesson", "search_lessons", "get_glossary", "get_library",
          "get_deck", "get_practice", "placement_advice", "lifetime_status", "lifetime_confirm", "get_sim", "sim_state",
          "get_questions", "get_chart", "commit", "canada_room", "get_backtests", "get_backtest", "commit_backtest", "get_club", "get_review", "recordings_page", "recordings_all", "recording_link", "principle_for", "principles_all",}
for name, (f, need) in sorted(anvil.server.CALLABLES.items()):
    if name in PUBLIC:
        continue
    assert need, "%s is callable by anyone: add require_user=True (or list it in PUBLIC in test_server.py)" % name

# ---------------------------------------------------------------------------------- New Dawn: simulator, reveals, backtests, club
S = M["Sim"]
MD = M["market_data"].DATA
as_user(None)
g = call("get_sim")
assert [e["id"] for e in g["eras"] if e["free"]] == ["a", "b"] and all(e["name"] == "" for e in g["eras"]), "decades stay unnamed until played"
r0 = ok(call("sim_state", "a", 80, "", ""))["state"]
assert r0["news"] and "name" not in r0 and "first" not in r0 and "2000" not in json.dumps(r0), "nothing gives the decade away"
# year 1 by hand: 80% x -9.03 + 20% x 16.66 = -3.892% -> 9,610.80; then +1,000 and 80% x -11.85 + 20% x 5.57 = -8.366% -> 9,723.09
r2 = ok(call("sim_state", "a", 80, "pp", "oo"))["state"]
assert r2["me"] == [10000, 9611, 9723] == r2["still"], r2["me"]
# half sold in year 1: 40% x -9.03 + 20% x 16.66 + 40% x 6.00 = 2.12% -> 10,212
assert ok(call("sim_state", "a", 80, "h", "w"))["state"]["me"][1] == 10212
assert ok(call("sim_state", "a", 80, "c", "w"))["state"]["me"][1] == 10600 and ok(call("sim_state", "a", 80, "s", "e"))["state"]["me"][1] == 9097
end = ok(call("sim_state", "a", 80, "sppccppppc", "eowwwoooow"))["state"]


def by_hand(moves):  # written again on purpose, without Sim's helpers
    v = 10000.0
    for k, m in enumerate(moves):
        st_, bi_, bo_ = MD[2000 + k][:3]
        v = (v + (1000 if k else 0)) * (1 + {"p": .8 * st_ + .2 * bo_, "c": bi_, "s": st_, "h": .4 * st_ + .2 * bo_ + .4 * bi_}[m] / 100)
    return v


assert abs(end["me"][-1] - by_hand("sppccppppc")) < 1 and abs(end["still"][-1] - by_hand("pppppppppp")) < 1
assert abs(sum(end["costs"]) + end["diff"]) <= 6 and end["name"].startswith("2000"), "the clicks add up to the whole gap"
assert end["paid_in"] == 19000
same = ok(call("sim_state", "b", 60, "pppppppppp", "oooooooooo"))["state"]
assert same["diff"] == 0 and same["clicks"] == [] and same["fall_me"] == same["fall_still"]
for a in (("z", 80, "", ""), ("a", 70, "", ""), ("a", 80, "x", "o"), ("a", 80, "p" * 11, "o" * 11), ("a", 80, "pp", "o"), (None, None, None, None)):
    bad(call("sim_state", *a))
assert denied("sim_save", "a", 80, "p" * 10, "o" * 10)
as_user(ana)
bad(call("sim_save", "a", 80, "ppp", "ooo"))
one = ok(call("sim_save", "a", 80, "sppccppppc", "eowwwoooow"))["id"]
assert ok(call("sim_save", "a", 80, "sppccppppc", "eowwwoooow"))["id"] == one, "a reload doesn't save twice"
gh = call("get_home")
assert gh["sim"]["diff"] == end["diff"] and gh["chart"]["q"]
assert call("get_sim")["runs"][0]["name"].startswith("2000")
as_user(bob)
bad(call("sim_delete", one))
assert call("get_home")["sim"]["example"]  # nobody's run yet: the made-up player
as_user(ana)
ok(call("sim_delete", one))
as_user(None)

for kind, bank in M["Reveal"].BANKS.items():
    ids = [x["id"] for x in bank]
    assert len(set(ids)) == len(ids)
    for x in bank:
        c = ok(call("commit", kind, x["id"], x["right"]))
        assert c["correct"] and c["answer"] and c["why"] and c["sources"], x["id"]
        assert not ok(call("commit", kind, x["id"], (x["right"] + 1) % len(x["options"])))["correct"]
        bad(call("commit", kind, x["id"], 9))
        bad(call("commit", kind, x["id"], None))
        for s_ in (x.get("before"), x.get("after")):
            assert s_ is None or all(len(p) == 2 for q_ in s_["series"] for p in q_["points"])
for kind in ("fund", "myth", "canada"):
    q = ok(call("get_questions", kind))
    assert not any(k in i for i in q["items"] for k in ("right", "answer", "why", "after")), "no answer before the pick"
bad(call("get_questions", "chart"))
bad(call("commit", "nope", "x", 0))
ch = ok(call("get_chart"))
assert ch["this_week"] and "answer" not in ch["item"]
bad(call("get_chart", "no-such-chart"))
wk = M["Reveal"].week_no
assert wk(dt.date(2026, 12, 21)) == 0 and wk(dt.date(2026, 12, 27)) == 0 and wk(dt.date(2026, 12, 28)) == 1
# TFSA room by hand: 18 in 2022, tax year 2027: 6,000 + 6,500 + 7,000 x 3 + 7,500 = 41,000; minus 10,000 put in, plus 2,000 taken out
room = ok(call("canada_room", 2022, 2027, 10000, 2000))
assert room["limits"] == 41000 and room["room"] == 33000
assert ok(call("canada_room", 2005, 2027, 0, 0))["limits"] == 116500, "the total the press quotes for someone eligible since 2009"
bad(call("canada_room", 2022, 2031, 0, 0))
bad(call("canada_room", "x", 2027, 0, 0))

for c in call("get_backtests")["cases"]:
    b = ok(call("get_backtest", c["id"]))
    assert "good" not in b and "right" not in b and len(b["points"]) > 5
    v = ok(call("commit_backtest", c["id"], 0))
    assert v["good"] and v["ask"]
    if not v["clean"]:
        assert v["stats"]["per_year"] < b["stats"]["per_year"], (c["id"], b["stats"], v["stats"])
        assert any(x["new"] for x in v["good"]), c["id"]
bad(call("get_backtest", "nope"))
bad(call("commit_backtest", "dates", 99))
cl = call("get_club")
assert len(cl["weeks"]) == 6 and all(sum(a["min"] for a in w["agenda"]) == 60 for w in cl["weeks"])

# the sale on: decades, cases and leader notes beyond the free ones are kept back; an account from before the sale keeps them
L_ = M["Lifetime"]
keep_, L_.unlocked = L_.unlocked, lambda user=None, s=None, was_free=False: user is not None and was_free
bad(call("sim_state", "c", 80, "", ""))
ok(call("sim_state", "a", 80, "", ""))
bad(call("get_backtest", "tuned"))
bad(call("commit_backtest", "tuned", 2))
assert [bool(w["leader"]) for w in call("get_club")["weeks"]] == [True, True, False, False, False, False]
as_user(ana)
ok(call("sim_state", "c", 80, "", ""))
L_.unlocked = keep_

# the wording review: nothing until an admin records one
as_user(None)
assert call("get_review") == {"review": None} and denied("admin_review")
as_user(bob)
assert denied("admin_review_save", "X Y", "", "2026-01-01")
as_user(admin)
bad(call("admin_review_save", "Test Person", "", ""))
bad(call("admin_review_save", "Test Person", "", "2999-01-01"))
bad(call("admin_review_save", "Test Person", "", "soon"))
ok(call("admin_review_save", "Test Person", "test", "2026-01-31"))
assert call("get_review")["review"]["date"] == "2026-01-31"
ok(call("admin_review_save", "", "", ""))
assert call("get_review") == {"review": None}
E_ = M["Extras"]
q_ = E_.myth_html("https://x.test", "cash-is-safe")
assert "40 of 98" not in q_ and "answer?pick=1" in q_ and "40 of 98" in E_.myth_html("https://x.test", "cash-is-safe", True, 1)
assert E_.myth_html("https://x.test", "nope") is None and "/myths/gold-inflation" in E_.myths_html("https://x.test")
as_user(None)


print("ALL OK (%d server functions)" % len(anvil.server.CALLABLES))
