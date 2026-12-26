import json

from anvil import *

from ._anvil_designer import CommitQTemplate
from ... import state

PICKS = "mi.picks"  # this browser's answers: {"myth/gold": 2, ...}


def picks():
    v = state.store_get(PICKS)
    try:
        return json.loads(v) if isinstance(v, str) else {}
    except ValueError:
        return {}


def picked(kind, item_id):
    return picks().get("%s/%s" % (kind, item_id))


class CommitQ(CommitQTemplate):
    """Commit first, then see. The answer is not in the page before the pick: commit() on the server sends it.
    on_commit(result) and on_next() are plain functions the page may set."""

    def __init__(self, **properties):
        self.on_commit, self.on_next = None, None
        self._q: dict = {}
        super().__init__(**properties)
        state.heading(self.question, 2)
        state.live(self.verdict)
        self.options_panel.add_event_handler("x-pick", self._pick)

    def show_question(self, q, count=""):
        self._q = q
        self.count_label.text, self.count_label.visible = count, bool(count)
        self.question.text = q["q"]
        self.before_box.visible = bool(q.get("before"))
        if q.get("before"):
            self.before_title.text = q["before_title"]
            self.before_chart.show_spec(q["before"])
            self.note.text, self.note.visible = q["note"], bool(q["note"])
        old = picked(q["kind"], q["id"])
        if old is None:
            self._options()
            self.found_box.visible, self.ask.visible = False, True
        else:
            self._commit(old, focus=False)

    def _options(self, r=None):
        self.options_panel.items = [{"i": i, "text": t, "on": bool(r) and i == r["pick"], "done": bool(r),
                                     "right": bool(r) and i == r["right"], "finding": self._q["kind"] == "myth"}
                                    for i, t in enumerate(self._q["options"])]

    def _pick(self, i, **event_args):
        self._commit(i, focus=True)

    def _commit(self, i, focus):
        q = self._q
        r = state.call("commit", q["kind"], q["id"], i)
        if not r:
            self._options()
            self.found_box.visible, self.ask.visible = False, True
            return
        p = picks()
        p["%s/%s" % (q["kind"], q["id"])] = i
        state.store_set(PICKS, json.dumps(p))
        self._options(r)
        self.ask.visible, self.found_box.visible = False, True
        if q["kind"] == "myth":
            self.verdict.text = r["right_text"] + ("" if r["correct"] else ". You said: %s" % q["options"][r["pick"]].lower())
        else:
            self.verdict.text = "Right." if r["correct"] else "Not quite. The answer: %s" % r["right_text"]
        self.verdict.role = ["ndmi-verdict", "is-right" if r["correct"] else "is-off"]
        self.answer.text, self.why.text = r["answer"], r["why"]
        self.limits_box.visible, self.limits.text = bool(r["limits"]), r["limits"]
        self.sources_panel.items = [s for s in r["sources"] if s.get("url")]
        self.after_box.visible = bool(r.get("after"))
        if r.get("after"):
            self.after_title.text = r["after_title"]
            self.after_chart.show_spec(r["after"])
        self.next_button.visible = self.on_next is not None
        if self.on_commit:
            self.on_commit(r)
        if focus and self.on_next is not None:
            state.focus(self.next_button)

    @handle("next_button", "click")
    def next_button_click(self, **event_args):
        if self.on_next:
            self.on_next()

    @handle("again_button", "click")
    def again_button_click(self, **event_args):
        p = picks()
        p.pop("%s/%s" % (self._q["kind"], self._q["id"]), None)
        state.store_set(PICKS, json.dumps(p))
        self.show_question(self._q, self.count_label.text)
        if self.on_commit:
            self.on_commit(None)
