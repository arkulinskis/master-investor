import json

from anvil import *

from ._anvil_designer import AdvisorTemplate
from ... import advisor_data, state

KEY = "mi.advisor"


class Advisor(AdvisorTemplate):
    """#advisor: a printable list of questions for a first meeting (advisor_data.py). Everything stays in this browser."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        self.asks_panel.add_event_handler("x-changed", self._changed)
        self.registers_panel.items = advisor_data.REGISTERS
        self._load()

    def _load(self):
        v = state.store_get(KEY)
        try:
            self._mine = json.loads(v) if isinstance(v, str) and v else {}
        except ValueError:
            self._mine = {}
        rows = []
        for g in advisor_data.ASK:
            for k, (qid, q, clear) in enumerate(g["items"]):
                m = self._mine.get(qid, {})
                rows.append({"id": qid, "q": q, "clear": clear, "head": g["title"] if k == 0 else "", "tick": m.get("tick", True), "note": m.get("note", "")})
        self._all = len(rows)
        self.asks_panel.items = rows
        self._count()

    def _count(self):
        off = len([m for m in self._mine.values() if not m.get("tick", True)])
        self.count.text = "%d of %d questions on your list" % (self._all - off, self._all)

    def _changed(self, id, tick, note, **event_args):
        self._mine[id] = {"tick": tick, "note": note}
        state.store_set(KEY, json.dumps(self._mine))
        self._count()

    @handle("print_button", "click")
    def print_button_click(self, **event_args):
        state.print_page()

    @handle("clear_button", "click")
    def clear_button_click(self, **event_args):
        if confirm("Clear every tick and note on this page?", buttons=[("Cancel", False), ("Clear", True)], role="app-dialog"):
            state.store_set(KEY, "")
            self._load()
