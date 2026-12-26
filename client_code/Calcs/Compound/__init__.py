from anvil import *

from ._anvil_designer import CompoundTemplate
from ... import calc, state


class Compound(CompoundTemplate):
    """Calculator: Compound. Recalculates on every keystroke (calc.wire); results go into a sheet of Items.SheetRow."""

    def __init__(self, **properties):
        super().__init__(**properties)
        calc.wire(self, [getattr(self, b) for b in self.BOXES])
        self.recalc()

    def fail(self, text):
        self.msg.text, self.msg.visible = text, True
        self.out_box.visible = False
        return None

    def ok(self, rows):
        self.msg.visible = False
        self.out_box.visible = True
        self.out_panel.items = rows

    BOXES = ("start_box", "monthly_box", "rate_box", "years_box", "infl_box", "fee_box")

    def recalc(self, **event_args):
        start, monthly, rate, years, infl, fee = [calc.num(getattr(self, b)) for b in self.BOXES]
        if None in (start, monthly, rate, years, infl, fee) or not 0 < years <= 80 or start < 0 or monthly < 0 or rate <= -100:
            return self.fail("Fill in every box: amounts of 0 or more, 1 to 80 years.")
        if not 0 <= fee < 20:
            return self.fail("The yearly fee must be 0 or more and under 20%.")
        n = int(round(years * 12))
        pts_v, pts_g = calc.grow(start, monthly, rate, years, fee), calc.grow(start, monthly, rate, years, 0)
        pts_p = [[y, start + monthly * round(y * 12)] for y, _ in pts_v]
        value, gross, paid = pts_v[-1][1], pts_g[-1][1], pts_p[-1][1]
        real = value / (1 + infl / 100.0) ** (n / 12.0)
        pairs = [("Value at the end", calc.money(value, 0)), ("You put in", calc.money(paid, 0)),
                 ("Growth on top", calc.money(value - paid, 0)),
                 ("Growth share of the total", calc.pct(100.0 * (value - paid) / value if value else 0)),
                 ("In today's money", calc.money(real, 0))]
        series = [{"points": pts_p, "tone": "muted", "kind": "line", "dash": True}]
        if fee > 0:
            pairs += [("Lost to fees", calc.money(gross - value, 0)), ("Value with no fees", calc.money(gross, 0))]
            series.append({"points": pts_g, "tone": "ink", "kind": "line", "dash": True})
            self.chart_title.text = "Value after fees (green), with no fees (dark dashes) and what you paid in (grey), by year"
        else:
            self.chart_title.text = "Value (green) against what you paid in (grey), by year"
        series.append({"points": pts_v, "tone": "brand", "kind": "area"})
        self.fees_link.visible = fee > 0
        state.set_attr(self.fees_link, "href", "#tools/fees/" + "~".join([str(self.start_box.text), str(self.monthly_box.text), str(self.rate_box.text),
                                                                           str(self.years_box.text), "0.1" if fee > 0.1 else "0", str(self.fee_box.text)]).replace(",", "").replace(" ", "").replace("%", ""))
        self.ok(calc.rows(pairs, mark=0))
        self.chart.show_spec({"label": "Value against money paid in", "x_fmt": "num", "y_fmt": "money", "series": series})
