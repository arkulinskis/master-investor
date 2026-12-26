from anvil import *

from ._anvil_designer import TextRowTemplate


class TextRow(TextRowTemplate):
    """A line of text with an optional lead (a number, minutes). item = {text, lead, kind}: kind "new" marks a code line."""

    def __init__(self, **properties):
        super().__init__(**properties)
        lead = self.item.get("lead")
        self.lead.text, self.lead.visible = str(lead or ""), lead not in (None, "")
        self.classes["is-new"] = self.item.get("kind") == "new"
