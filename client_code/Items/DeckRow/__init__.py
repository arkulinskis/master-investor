from anvil import *

from ._anvil_designer import DeckRowTemplate
from ... import state


class DeckRow(DeckRowTemplate):
    """A ruled row that opens something. item = {url, text, num, side, on, tab (new tab)}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        it = self.item
        state.set_attr(self, "href", it["url"])
        self.num.text, self.num.visible = str(it.get("num") or ""), bool(it.get("num"))
        self.side.text, self.side.visible = it.get("side") or "", bool(it.get("side"))
        self.classes["no-num"] = not it.get("num")
        self.classes["on"] = bool(it.get("on"))
        if it.get("on"):
            state.set_attr(self, "aria-current", "true")
        if it.get("tab"):
            state.set_attr(self, "target", "_blank")
            state.set_attr(self, "rel", "noopener")
