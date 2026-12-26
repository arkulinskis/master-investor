from anvil import *

from ._anvil_designer import LabRowTemplate
from ... import state


class LabRow(LabRowTemplate):
    """A part of the Lab. item = {url, icon, title, text, side}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        state.set_attr(self, "href", self.item["url"])
        self.icon.classes.add("ic-" + self.item["icon"])
        self.side.text, self.side.visible = self.item.get("side") or "", bool(self.item.get("side"))
