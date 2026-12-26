from anvil import *
import anvil.server

from ._anvil_designer import ClubTemplate
from ... import lifetime, router, state


class Club(ClubTemplate):
    """#club/<week>: the six-week club course (server: club_data.py through Extras.get_club)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        state.heading(self.week_title, 2)
        d = anvil.server.call("get_club")
        n = int(args[0]) if args and args[0].isdigit() and 1 <= int(args[0]) <= len(d["weeks"]) else 1
        w = d["weeks"][n - 1]
        self.weeks_panel.items = [{"url": router.href("club", x["n"]), "num": x["n"], "text": x["title"], "on": x["n"] == n} for x in d["weeks"]]
        self.week_title.text = "Week %d: %s" % (n, w["title"])
        self.goal.text = w["goal"]
        self.agenda_panel.items = [{"lead": "%d min" % a["min"], "text": a["text"]} for a in w["agenda"]]
        self.read_panel.items = [{"url": r["url"], "text": r["label"], "side": "%d min" % r["minutes"]} for r in w["read"]]
        self.app_panel.items = [{"url": a["url"], "text": a["label"]} for a in w["app"]]
        self.desk_panel.items = [{"url": a["url"], "text": a["label"], "num": i + 1, "side": "Open", "tab": True} for i, a in enumerate(w["desk"])]
        self.question.text = w["question"]
        self.dom_nodes["task"].textContent = w["task"]
        self.leader_box.visible = self.handout_box.visible = w["open"]
        self.locked_box.visible, self.locked_note.text = not w["open"], w["locked_note"]
        self.leader_panel.items = [{"text": t} for t in w["leader"]]
        self.handout_title.text = "Week %d: %s" % (n, w["title"])
        self.handout_panel.items = [{"text": t} for t in w["handout"]]
        self.rules_panel.items = [{"lead": i + 1, "text": t} for i, t in enumerate(d["rules"])]

    @handle("print_button", "click")
    def print_button_click(self, **event_args):
        state.print_page()

    @handle("offer_button", "click")
    def offer_button_click(self, **event_args):
        if lifetime.gate("The club leader pack", was_free=True):
            router.show()
