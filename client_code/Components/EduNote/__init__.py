from anvil import *

from ._anvil_designer import EduNoteTemplate
from ... import state

_c: dict = {"review": None, "asked": False}


def forget():
    """After an admin changed the review."""
    _c["asked"] = False


class EduNote(EduNoteTemplate):
    """The shared "education, not advice" note. Who reviewed the wording shows only if an admin recorded it (Extras.py)."""

    @handle("", "show")
    def form_show(self, **event_args):
        if not _c["asked"]:
            r = state.call_quiet("get_review")
            if r is None:
                return
            _c["review"], _c["asked"] = r.get("review"), True
        v = _c["review"]
        self.review_label.visible = bool(v)
        if v:
            self.review_label.text = "Wording reviewed on %s by %s%s." % (v["date"], v["name"], ", " + v["role"] if v.get("role") else "")
