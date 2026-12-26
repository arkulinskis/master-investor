from anvil import *

from ._anvil_designer import RunRowTemplate
from ... import calc, router, state


class RunRow(RunRowTemplate):
    """A finished simulator run. item = a row from get_sim()["runs"]. Raises x-gone on the RepeatingPanel after deleting."""

    def __init__(self, **properties):
        super().__init__(**properties)
        r = self.item
        self.when.text = state.short_date(r["when"])
        self.title.text = "%s, %d%% stocks" % (r["name"], r["plan"])
        self.diff.text = ("+" if r["diff"] > 0 else "") + calc.money(r["diff"], 0)
        state.set_attr(self.open_link, "href", router.href("sim", r["era"], r["plan"], r["moves"], r["moods"]))
        state.set_control_attr(self.delete_button, "aria-label", "Delete this run")

    @handle("delete_button", "click")
    def delete_button_click(self, **event_args):
        if confirm("Delete this run?", buttons=[("Cancel", False), ("Delete", True)], role="app-dialog"):
            if state.call("sim_delete", self.item["id"]):
                self.parent.raise_event("x-gone")
