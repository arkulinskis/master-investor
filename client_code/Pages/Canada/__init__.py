from anvil import *
import anvil.server

from ._anvil_designer import CanadaTemplate
from ... import calc, state
from ...Components.CommitQ import picked


class Canada(CanadaTemplate):
    """#canada: TFSA, RRSP and FHSA compared, a TFSA room sum and questions. Rules, limits and links: server quiz_canada.py."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        d = anvil.server.call("get_questions", "canada")
        y, m, day = d["checked"].split("-")
        self.checked.text = "Checked against the Canada Revenue Agency's pages on %d %s %s. Each row links to the page it comes from." % (int(day), state.MONTHS_LONG[int(m) - 1], y)
        self.table_panel.items = [{"cells": [r["what"], r["tfsa"], r["rrsp"], r["fhsa"]], "links": [dict(p, label=p["label"].replace("CRA: ", "")) for p in r["pages"]]} for r in d["rows"]]
        self.pages_panel.items = d["pages"]
        self._items = d["items"]
        ids = [x["id"] for x in self._items]
        self._show(next((i for i, x in enumerate(ids) if picked("canada", x) is None), 0))
        self._room()

    def _show(self, i):
        self._i = i
        self.q.on_next = self._next if i < len(self._items) - 1 else None
        self.q.show_question(self._items[i], "Question %d of %d" % (i + 1, len(self._items)))

    def _next(self):
        self._show(self._i + 1)

    def _room(self):
        boxes = [calc.num(b) for b in (self.first_box, self.year_box, self.in_box, self.out_box_in)]
        if None in boxes:
            return self._bad("Fill in every box with a number.")
        r = anvil.server.call("canada_room", *boxes)
        if not r["ok"]:
            return self._bad(r["error"])
        room = r["room"]
        self.room_panel.items = calc.rows([
            ("Limits %d to %d" % (r["first"], r["year"]), calc.money(r["limits"], 0)), ("- put in so far", calc.money(boxes[2], 0)),
            ("+ taken out before %d" % r["year"], calc.money(boxes[3], 0)), ("Room for %d" % r["year"], calc.money(room, 0))], mark=3)
        self.room_sheet.visible = True
        self.room_note.text = "" if room >= 0 else "Below zero means more was put in than the rule allows. The CRA charges 1% a month on the excess."

    def _bad(self, text):
        self.room_sheet.visible = False
        self.room_note.text = text

    @handle("room_button", "click")
    def room_button_click(self, **event_args):
        self._room()
