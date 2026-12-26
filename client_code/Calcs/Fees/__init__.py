from anvil import *

from ._anvil_designer import FeesTemplate
from ... import calc, state


def squares(paid, kept, gone):
    """100 squares shared out over three amounts (largest remainders, so they always add up to 100)."""
    total = paid + kept + gone
    if total <= 0:
        return [100, 0, 0]
    raw = [100.0 * max(0, v) / total for v in (paid, kept, gone)]
    out = [int(v) for v in raw]
    for i in sorted(range(3), key=lambda k: out[k] - raw[k])[:100 - sum(out)]:
        out[i] += 1
    return out


class Fees(FeesTemplate):
    """Calculator: Fee microscope (#tools/fees). The Compound calculator's fee box, taken apart: two fees side by side,
    a guess before the answer, the final amount as 100 squares, and what a year costs in money at the start and the end."""

    BOXES = ("start_box", "monthly_box", "rate_box", "years_box", "a_box", "b_box")

    def __init__(self, **properties):
        super().__init__(**properties)
        self._open = False
        state.live(self.told)
        calc.wire(self, [getattr(self, b) for b in self.BOXES])
        self.recalc()

    def _fail(self, text):
        self.msg.text, self.msg.visible = text, True
        self.ask_box.visible = self.told_box.visible = self.chart_box.visible = False

    def recalc(self, **event_args):
        start, monthly, rate, years, a, b = [calc.num(getattr(self, x)) for x in self.BOXES]
        if None in (start, monthly, rate, years, a, b) or not 1 <= years <= 60 or start < 0 or monthly < 0 or not -50 < rate <= 50:
            return self._fail("Fill in every box: amounts of 0 or more, 1 to 60 years, a return up to 50%.")
        if start + monthly <= 0:
            return self._fail("Put in something: a starting amount or a monthly one.")
        if not 0 <= a < 20 or not 0 <= b < 20:
            return self._fail("Yearly fees must be 0 or more and under 20%.")
        self.msg.visible = False
        none, va, vb = [calc.grow(start, monthly, rate, years, f) for f in (0, a, b)]
        end, ea, eb = none[-1][1], va[-1][1], vb[-1][1]
        paid = start + monthly * int(round(years * 12))
        self._share = 100.0 * (end - eb) / end if end else 0
        self.ask_text.text = "After %g years, how much of the final amount has a yearly fee of %g%% taken?" % (years, b)
        self.ask_box.visible, self.told_box.visible, self.chart_box.visible = not self._open, self._open, self._open
        if not self._open:
            return
        guess = calc.num(self.guess_box)
        words = "%s of it: %s." % (calc.pct(self._share), calc.money(end - eb, 0))
        if guess is not None:
            words += " You guessed %s." % calc.pct(guess, 0)
        self.told.text = words
        for f, v, cap, grid in ((a, ea, "cap_a", "grid_a"), (b, eb, "cap_b", "grid_b")):
            # when the value is below what was paid in, the fee and the market took part of the savings themselves
            p, k, g = squares(min(paid, v), max(0, v - paid), end - v)
            self.dom_nodes[cap].textContent = "Fee %g%%: you keep %d of 100" % (f, 100 - g)
            self.dom_nodes[grid].innerHTML = '<i class="p"></i>' * p + '<i class="k"></i>' * k + '<i class="f"></i>' * g

        def cost(points, fee, i):
            return points[i][1] * fee / 100.0
        last = len(va) - 2 if len(va) > 1 else 0
        self.out_panel.items = [{"cells": ["", "Fund A", "Fund B"], "head": True},
                                {"cells": ["Value at the end", calc.money(ea, 0), calc.money(eb, 0)], "mark": 2 if b > a else 1},
                                {"cells": ["Gone to the fee", calc.money(end - ea, 0), calc.money(end - eb, 0)]},
                                {"cells": ["Share of the no-fee amount", calc.pct(100 * (end - ea) / end), calc.pct(100 * (end - eb) / end)]},
                                {"cells": ["Fee in year 1, on the opening value", calc.money(cost(va, a, 0), 0), calc.money(cost(vb, b, 0), 0)]},
                                {"cells": ["Fee in the last year, on its opening value", calc.money(cost(va, a, last), 0), calc.money(cost(vb, b, last), 0)]},
                                {"cells": ["You paid in", calc.money(paid, 0), calc.money(paid, 0)]}]
        self.chart.show_spec({"label": "Value by year with each fee", "x_fmt": "num", "y_fmt": "money", "series": [
            {"points": none, "tone": "muted", "kind": "line", "dash": True, "name": "No fee"},
            {"points": va, "tone": "brand", "kind": "line", "name": "Fund A"}, {"points": vb, "tone": "bad", "kind": "line", "name": "Fund B"}]})

    @handle("show_button", "click")
    def show_button_click(self, **event_args):
        self._open = True
        self.recalc()

    @handle("guess_box", "pressed_enter")
    def guess_box_pressed_enter(self, **event_args):
        self.show_button_click()
