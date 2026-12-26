from anvil import *
import anvil.server
from anvil.js import window

from ._anvil_designer import MythsTemplate
from ... import router, state
from ...Components.CommitQ import picked


class Myths(MythsTemplate):
    """#myths/<id>: common beliefs, commit first, then the test (server: quiz_myths.py; public pages at /myths)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        self._items = anvil.server.call("get_questions", "myth")["items"]
        ids = [x["id"] for x in self._items]
        at = args[0] if args and args[0] in ids else next((i for i in ids if picked("myth", i) is None), ids[0])
        self._i = ids.index(at)
        self.q.on_commit = lambda r: self._draw_list()
        self.q.on_next = self._next if self._i < len(ids) - 1 else None
        self.q.show_question(dict(self._items[self._i], q="“%s”" % self._items[self._i]["q"]))
        self._draw_list()

    def _draw_list(self):
        self.list_panel.items = [{"url": router.href("myths", x["id"]), "num": k + 1, "text": x["q"], "on": k == self._i,
                                  "side": "Seen" if picked("myth", x["id"]) is not None else ""} for k, x in enumerate(self._items)]

    def _next(self):
        router.go("myths", self._items[self._i + 1]["id"])

    @handle("share_button", "click")
    def share_button_click(self, **event_args):
        url = window.location.origin + "/myths/" + self._items[self._i]["id"]
        state.copy(url)
