import json

from anvil import *
import anvil.server

from ._anvil_designer import BacktestsTemplate
from ... import calc, lifetime, router, state

DONE = "mi.backtests"  # this browser's answers: {"average": 2, ...}


def _done():
    v = state.store_get(DONE)
    try:
        return json.loads(v) if isinstance(v, str) and v else {}
    except ValueError:
        return {}


class Backtests(BacktestsTemplate):
    """#backtests/<case>: read the chart and the code, commit to a flaw, then see the honest version (server: Backtests.py)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        state.heading(self.case_title, 2)
        state.heading(self.good_title, 2)
        state.live(self.verdict)
        self.options_panel.add_event_handler("x-pick", self._pick)
        self._cases = anvil.server.call("get_backtests")["cases"]
        ids = [c["id"] for c in self._cases]
        done = _done()
        start = args[0] if args and args[0] in ids else next((c["id"] for c in self._cases if c["open"] and c["id"] not in done), ids[0])
        self._open(start)

    def _draw_list(self):
        done = _done()
        self.cases_panel.items = [{"url": router.href("backtests", c["id"]), "num": c["n"], "text": c["title"], "on": c["id"] == self._id,
                                   "side": "Lifetime" if not c["open"] else ("Seen" if c["id"] in done else "")} for c in self._cases]

    def _open(self, case_id):
        self._id = case_id
        self._draw_list()
        case = next(c for c in self._cases if c["id"] == case_id)
        self.locked_part.visible, self.case_part.visible = not case["open"], case["open"]
        if not case["open"]:
            return
        d = state.call("get_backtest", case_id)
        if not d:
            self.case_part.visible = False
            return
        self._d = d
        self.case_title.text, self.claim.text = d["title"], d["claim"]
        self._stats(d["stats"], None)
        self.code.text = d["code"].strip("\n")
        self.tools_box.visible, self.tools.text = bool(d["tools"]), d["tools"].strip("\n")
        self.chart_title.text = ("Real US yearly returns, growth of 100" if d["real"] else "Invented prices from a fixed seed, growth of 100") + ", by year"
        self.chart.show_spec({"label": "Growth of 100 in the test", "x_fmt": "num", "y_fmt": "num", "series": [{"points": d["points"], "tone": "brand", "kind": "area"}]})
        self.found_box.visible = False
        self.options_panel.items = [{"i": i, "text": t} for i, t in enumerate(d["options"])]
        old = _done().get(case_id)
        if old is not None:
            self._pick(old, quiet=True)

    def _stats(self, a, b):
        def line(s):
            return "100 became %s · %s a year · worst fall %s" % (calc.money(s["end"], 0), calc.pct(s["per_year"]), calc.pct(s["worst"]))
        self.stats.text = line(a) if b is None else "As shown: %s\nHonest: %s" % (line(a), line(b))

    def _pick(self, i, quiet=False, **event_args):
        r = state.call("commit_backtest", self._id, i)
        if not r:
            return
        done = _done()
        done[self._id] = i
        state.store_set(DONE, json.dumps(done))
        d = self._d
        self.options_panel.items = [{"i": k, "text": t, "done": True, "on": k == r["pick"], "right": k == r["right"]} for k, t in enumerate(d["options"])]
        self.found_box.visible = True
        self.verdict.text = "Right." if r["correct"] else "Not this time. %s." % r["right_text"]
        self.verdict.role = ["ndmi-verdict", "is-right" if r["correct"] else "is-off"]
        self.why.text, self.fix.text, self.ask.text = r["why"], r["fix"], r["ask"]
        self.good_title.text = "Compared with simply holding" if r["clean"] else "The honest version. Marked lines are new"
        self.good_panel.items = [{"text": x["t"] or " ", "kind": "new" if x["new"] else ""} for x in r["good"]]
        self._stats(d["stats"], r["stats"])
        self.chart.show_spec({"label": "The test as shown against the honest one", "x_fmt": "num", "y_fmt": "num", "series": [
            {"points": d["points"], "tone": "bad" if not r["clean"] else "brand", "kind": "line", "name": "As shown", "dash": not r["clean"]},
            {"points": r["points"], "tone": "brand" if not r["clean"] else "muted", "kind": "line", "name": "Honest" if not r["clean"] else "Holding"}]})
        self._draw_list()
        ids = [c["id"] for c in self._cases]
        self.next_button.visible = ids.index(self._id) < len(ids) - 1
        if not quiet:
            state.focus(self.next_button)

    @handle("next_button", "click")
    def next_button_click(self, **event_args):
        ids = [c["id"] for c in self._cases]
        router.go("backtests", ids[ids.index(self._id) + 1])

    @handle("offer_button", "click")
    def offer_button_click(self, **event_args):
        if lifetime.gate("The other backtest cases", was_free=True):
            router.show()
