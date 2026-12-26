from anvil import *

from ._anvil_designer import OptionBtnTemplate
from ... import state


class OptionBtn(OptionBtnTemplate):
    """One answer to commit to. item = {i, text, on, done, right}: on = the person's pick, done = the answer is known.
    Raises x-pick(i=...) on the RepeatingPanel."""

    def __init__(self, **properties):
        super().__init__(**properties)
        it = self.item
        done = it.get("done")
        self.pick_button.enabled = not done
        state.set_control_attr(self.pick_button, "aria-pressed", "true" if it.get("on") else "false")
        self.classes["is-on"] = bool(it.get("on"))
        self.classes["is-right"] = bool(done and it.get("right"))
        self.classes["is-off"] = bool(done and it.get("on") and not it.get("right"))
        words = []
        if done and it.get("on"):
            words.append("Your answer")
        if done and it.get("right"):
            words.append("The finding" if it.get("finding") else "The answer")
        self.note.text = " · ".join(words)
        self.note.visible = bool(words)

    @handle("pick_button", "click")
    def pick_button_click(self, **event_args):
        self.parent.raise_event("x-pick", i=self.item["i"])
