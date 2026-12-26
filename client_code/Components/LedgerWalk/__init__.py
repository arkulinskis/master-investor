import anvil.js
from anvil import *
from anvil.js import window

from ._anvil_designer import LedgerWalkTemplate
from ... import calc, state


class LedgerWalk(LedgerWalkTemplate):
    """Ten years of a simulator run in 3D (theme/assets/mi-nd.js) with the exact numbers of the chosen year under it.
    show_run(run, who, caption): run = a state from Sim.py (me, still, rows, years). The buttons and a click on a stack
    choose the year, so everything in the picture can also be read and reached with a keyboard."""

    def __init__(self, **properties):
        self._run: dict = {}
        self._scene, self._shown, self._i, self._extra = None, False, 0, ""
        super().__init__(**properties)
        state.set_control_attr(self.back_button, "aria-label", "The year before")
        state.set_control_attr(self.next_button, "aria-label", "The next year")

    def show_run(self, run, who="Your decisions", caption=""):
        self._run = run
        self.me_key.text = who
        self._extra = caption
        self._i = run["played"]
        self.walk_button.visible = run["played"] > 1
        self._read(self._i)
        self._draw()

    def _spec(self):
        r = self._run
        return {"me": r["me"], "still": r["still"], "years": r["years"]}

    def _draw(self):
        if not self._shown or not self._run or not window.get("MIWalk"):
            return
        if self._scene is None:
            self._scene = window.MIWalk.mount(self.dom_nodes["stage"], self._spec(), anvil.js.report_exceptions(self._step))
        else:
            self._scene.set(self._spec())
        self.caption.text = ("One sheet of paper is %s. " % calc.money(self._scene.sheet(), 0)) + self._extra

    def _step(self, i, walking):
        self._i = int(i)
        self._read(self._i)
        self.walk_button.text = "Stop" if walking else "Walk the years"

    def _read(self, i):
        r = self._run
        me, still = r["me"][i], r["still"][i]
        first = r.get("first")
        self.year_label.text = "Start" if i == 0 else ("End of year %d" % i + (" (%d)" % (first + i - 1) if first else ""))
        self.me_label.text = calc.money(me, 0)
        self.still_label.text = calc.money(still, 0)
        gap = me - still
        self.gap_label.text = ("+" if gap > 0 else "") + calc.money(gap, 0)
        if i:
            row = r["rows"][i - 1]
            felt = (", felt " + row["mood"]) if row["mood"] else ""
            self.move_label.text = "%s%s. Stocks that year: %s" % (row["move_text"], felt, ("+" if row["stocks"] > 0 else "") + calc.pct(row["stocks"]))
        else:
            self.move_label.text = "Both rows start with the same money."
        for b, off in ((self.back_button, i == 0), (self.next_button, i >= r["played"])):
            b.enabled = not off

    def _go(self, i):
        if self._scene is not None:
            self._scene.go(i)
        else:
            self._step(i, False)

    @handle("back_button", "click")
    def back_button_click(self, **event_args):
        self._go(max(0, self._i - 1))

    @handle("next_button", "click")
    def next_button_click(self, **event_args):
        self._go(min(self._run["played"], self._i + 1))

    @handle("walk_button", "click")
    def walk_button_click(self, **event_args):
        if self._scene is None:
            return
        if self.walk_button.text == "Stop":
            self._scene.go(self._i)
        elif not self._scene.walk(True):  # reduced motion: step through with the buttons instead
            self._go(0 if self._i >= self._run["played"] else self._i + 1)

    @handle("", "show")
    def form_show(self, **event_args):
        self._shown = True
        self._draw()

    @handle("", "hide")
    def form_hide(self, **event_args):
        self._shown = False
        if self._scene is not None:
            self._scene.dispose()
            self._scene = None
