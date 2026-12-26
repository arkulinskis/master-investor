from anvil import *

from ._anvil_designer import PlanFieldTemplate


class PlanField(PlanFieldTemplate):
    """One line of the plan. item = {id, ask, hint, text}. Raises x-changed(id, text) on the RepeatingPanel."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.box.text, self.box.placeholder = self.item["text"], self.item["hint"]

    @handle("box", "change")
    def box_change(self, **event_args):
        self.parent.raise_event("x-changed", id=self.item["id"], text=self.box.text or "")
