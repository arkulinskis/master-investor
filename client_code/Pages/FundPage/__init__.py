from anvil import *
import anvil.server

from ._anvil_designer import FundPageTemplate
from ... import router, state
from ...Components.CommitQ import picked


class FundPage(FundPageTemplate):
    """#fund-page/<line>: an invented fund's fact sheet, one question per line (server: Reveal.py, quiz_fund.py)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        state.heading(self.fund_name, 2)
        d = anvil.server.call("get_questions", "fund")
        self._items, self._sheet = d["items"], d["sheet"]
        self.fund_name.text, self.fund_sub.text, self.invented.text = self._sheet["name"], self._sheet["sub"], self._sheet["invented"]
        ids = [x["id"] for x in self._items]
        at = args[0] if args and args[0] in ids else next((i for i in ids if picked("fund", i) is None), ids[0])
        self._i = ids.index(at)
        self.q.on_commit = lambda r: self._draw_rows()
        self.q.on_next = self._next if self._i < len(ids) - 1 else None
        self.q.show_question(self._items[self._i], "Line %d of %d" % (self._i + 1, len(ids)))
        self._draw_rows()

    def _draw_rows(self):
        here = self._items[self._i]["id"]
        self.rows_panel.items = [{"url": router.href("fund-page", r["id"]), "text": r["label"], "side": r["value"], "on": r["id"] == here,
                                  "num": "✓" if picked("fund", r["id"]) is not None else "·"} for r in self._sheet["rows"]]
        n = len([x for x in self._items if picked("fund", x["id"]) is not None])
        self.score.text = "%d of %d lines done. Kept in this browser." % (n, len(self._items)) if n else ""

    def _next(self):
        router.go("fund-page", self._items[self._i + 1]["id"])
