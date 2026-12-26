from anvil import *

from ._anvil_designer import CellsRowTemplate


class CellsRow(CellsRowTemplate):
    """A row of a comparison table (four cells, then links to the official pages). On a phone every cell gets its column
    name in front. item = {cells: [4 texts], heads: [3 column names], links: [{label, url}]}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        for i, lab in enumerate((self.c0, self.c1, self.c2, self.c3)):
            lab.text = self.item["cells"][i]
        self.links.items = self.item.get("links") or []
