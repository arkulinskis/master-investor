import json

from anvil import *

from ._anvil_designer import PlanTemplate
from ... import calc, state
from ... import history_data as H

KEY = "mi.plan"
FIELDS = [
    ("why", "This money is for", "A first home, retirement, a year off"),
    ("when", "I need it in", "The year, or the earliest year"),
    ("not", "Money I keep out of this", "Rent, emergencies, anything I need soon"),
    ("save", "I put in", "How much, how often, on which day"),
    ("mix", "My mix, and why it is not riskier or safer", "In words I would say to a friend"),
    ("cost", "What it costs me a year, in money", "Inside the funds and around them"),
    ("look", "I look at it", "How often, and what I do when I look"),
    ("fall", "When it falls by a third, I will", "Be exact: who I call, what I wait for, what I don't open"),
    ("boom", "When everybody is getting rich, I will", "What I won't chase"),
    ("change", "I change this plan only when", "My life changes, not the news"),
]


class Plan(PlanTemplate):
    """#plan: a one-page plan in the person's own words, printable, kept in this browser. Beside it the worst fall their mix
    has had at year ends since 1928 (history_data.py, put back to the split every year)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        self.fields_panel.add_event_handler("x-changed", self._changed)
        calc.wire(self, [self.mix_box, self.amount_box])
        self._load()

    def _load(self):
        v = state.store_get(KEY)
        try:
            self._mine = json.loads(v) if isinstance(v, str) and v else {}
        except ValueError:
            self._mine = {}
        self.fields_panel.items = [{"id": a, "ask": b, "hint": c, "text": self._mine.get(a, "")} for a, b, c in FIELDS]
        self.mix_box.text, self.amount_box.text = self._mine.get("n_mix", "60"), self._mine.get("n_amount", "50000")
        self.recalc()

    def _keep(self):
        state.store_set(KEY, json.dumps(self._mine))

    def _changed(self, id, text, **event_args):
        self._mine[id] = text
        self._keep()

    def recalc(self, **event_args):
        w, amt = calc.num(self.mix_box), calc.num(self.amount_box)
        ok = w is not None and 0 <= w <= 100 and amt is not None and 0 < amt < 1e12
        self.fall_sheet.visible = ok
        if not ok:
            self.fall_note.text = "Stocks from 0 to 100, and an amount above 0."
            return
        self._mine["n_mix"], self._mine["n_amount"] = self.mix_box.text, self.amount_box.text
        if event_args:
            self._keep()
        fall, a, b, one, one_year = worst(w)
        self.fall_panel.items = calc.rows([
            ("Worst single year (%d)" % one_year, calc.pct(100 * one)), ("On your amount", calc.money(amt * one, 0)),
            ("Deepest fall (%d to %d)" % (a, b), calc.pct(100 * fall)), ("On your amount", calc.money(amt * fall, 0))], mark=3)
        self.fall_note.text = ("US stocks and 10-year government bonds, %d to %d, year ends, dividends in, before fees, taxes and inflation. "
                               "Falls inside a year were deeper. The next one can be worse." % (H.FIRST, H.LAST))

    @handle("print_button", "click")
    def print_button_click(self, **event_args):
        state.print_page()

    @handle("clear_button", "click")
    def clear_button_click(self, **event_args):
        if confirm("Clear the whole plan?", buttons=[("Cancel", False), ("Clear", True)], role="app-dialog"):
            state.store_set(KEY, "")
            self._load()


def worst(stock_pct):
    """(deepest fall between year ends, its first and last year, worst single year, that year)."""
    v = peak = 1.0
    peak_y = H.FIRST - 1
    deep, low, year = (0.0, H.FIRST, H.FIRST), 9.0, H.FIRST
    for y in range(H.FIRST, H.LAST + 1):
        s, _, bond = H.RETURNS[y]
        r = (stock_pct * s + (100 - stock_pct) * bond) / 10000.0
        if r < low:
            low, year = r, y
        v *= 1 + r
        if v > peak:
            peak, peak_y = v, y
        if v / peak - 1 < deep[0]:
            deep = (v / peak - 1, peak_y, y)
    return deep[0], deep[1], deep[2], low, year
