from anvil import *
import anvil.js
from anvil.js import window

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
            self.add_event_handler("show", self._into_view)
        if it.get("tab"):
            state.set_attr(self, "target", "_blank")
            state.set_attr(self, "rel", "noopener")

    def _into_view(self, **event_args):
        if getattr(window, "MIStrip", None):
            window.MIStrip(anvil.js.get_dom_node(self).querySelector("a, .ndmi-row") or anvil.js.get_dom_node(self))
