from anvil import *
import anvil.server

from ._anvil_designer import LabTemplate
from ... import lab_data, state


class Lab(LabTemplate):
    """#lab: everything to practise on (lab_data.py), with this week's chart open beside it."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.title, 1)
        self.rows_panel.items = lab_data.ROWS
        self.q.show_question(anvil.server.call("get_chart")["item"])
