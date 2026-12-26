from anvil import *

from ._anvil_designer import AskRowTemplate
from ... import state


class AskRow(AskRowTemplate):
    """One question for an adviser: a tick (take it to the meeting) and room for the answer.
    item = {id, q, clear, head, tick, note}. Raises x-changed(id, tick, note) on the RepeatingPanel."""

    def __init__(self, **properties):
        super().__init__(**properties)
        it = self.item
        self.head.text, self.head.visible = it.get("head") or "", bool(it.get("head"))
        state.heading(self.head, 2)
        self.tick.text, self.tick.checked = it["q"], it["tick"]
        self.clear.text = "A clear answer: " + it["clear"]
        self.note.text = it["note"]
        state.set_control_attr(self.note, "aria-label", "Their answer to: " + it["q"])
        self._mark()

    def _mark(self):
        self.classes["is-out"] = not self.tick.checked

    def _tell(self):
        self._mark()
        self.parent.raise_event("x-changed", id=self.item["id"], tick=bool(self.tick.checked), note=self.note.text or "")

    @handle("tick", "change")
    def tick_change(self, **event_args):
        self._tell()

    @handle("note", "change")
    def note_change(self, **event_args):
        self._tell()
