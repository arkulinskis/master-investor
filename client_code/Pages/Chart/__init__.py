from anvil import *
import anvil.server

from ._anvil_designer import ChartTemplate
from ... import router, state


class Chart(ChartTemplate):
    """#chart (this week's) and #chart/<id> (an earlier one): one chart, commit to a reading, then the finding."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        d = state.call("get_chart", args[0] if args else None) or anvil.server.call("get_chart")
        if d["this_week"]:
            self.when.text = "Everybody gets the same chart this week. The next one opens on %s." % state.short_date(d["next_on"])
        else:
            self.when.text = "An earlier chart."
        self.q.show_question(d["item"])
        self.past_box.visible = bool(d["past"]) or not d["this_week"]
        rows = [] if d["this_week"] else [{"url": "#chart", "text": "This week's chart"}]
        self.past_panel.items = rows + [{"url": router.href("chart", p["id"]), "text": p["q"], "on": bool(args) and p["id"] == args[0]} for p in d["past"]]
        self.about.text = ("The series has %d charts. %sYour answer is kept in this browser only." % (
            d["total"], "You are in the second round, so you may have met this one before. " if d["again"] else "After the last one it starts again. "))
