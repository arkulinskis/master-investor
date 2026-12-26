from anvil import *

from ._anvil_designer import EraOptTemplate
from ... import state


class EraOpt(EraOptTemplate):
    """A decade to live through. item = an era from get_sim() plus "on". Raises x-era(era=item) on the RepeatingPanel."""

    def __init__(self, **properties):
        super().__init__(**properties)
        it = self.item
        words = it["name"] or it["hint"]
        if not it["open"]:
            words += " · Lifetime"
        self.hint.text = words
        self.classes["on"] = bool(it.get("on"))
        state.set_control_attr(self.era_button, "aria-pressed", "true" if it.get("on") else "false")

    @handle("era_button", "click")
    def era_button_click(self, **event_args):
        self.parent.raise_event("x-era", era=self.item)
