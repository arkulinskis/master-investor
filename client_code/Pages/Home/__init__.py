from anvil import *
import anvil.server

from ._anvil_designer import HomeTemplate
from ... import calc, router, simstore, state


class Home(HomeTemplate):
    """#home ("Today"), the member's page: the one next step, what else is waiting, the last simulator run as a walk,
    this week, track progress and saved lessons."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        state.heading(self.hello, 1)
        state.heading(self.now_title, 2)
        state.heading(self.walk_title, 2)
        simstore.flush()
        me = state.me() or {}
        first = (me.get("name") or "").split(" ")[0]
        d = anvil.server.call("get_home")
        s = d["stats"]
        self.hello.text = "Hello" if first in ("", "Member") else "Hello, %s" % first
        self.sub.text = "%d of %d lessons done · %d of %d cards seen" % (s["lessons_done"], s["lessons"], s["cards_seen"], s["cards"])
        self._steps(d, s)
        run = d["sim"]
        if run.get("example"):
            self.walk_title.text = "Ten years of somebody else's decisions"
            self.walk.show_run(run, "Their decisions", "An example player. Your own run shows here once you have played one.")
            self.walk_link_label.text = "Play your own ten years"
        else:
            self.walk_title.text = "Your last ten years: %s%s" % ("+" if run["diff"] > 0 else "", calc.money(run["diff"], 0))
            self.walk.show_run(run, "Your decisions", run["name"] + ".")
            self.walk_link_label.text = "The bill, click by click"
            state.set_attr(self.walk_link, "href", router.href("sim", run["era"], run["plan"], run["moves"], run["moods"]))
        top = max([w["cards"] + 3 * w["lessons"] for w in d["week"]] + [1])
        self.week_panel.items = [dict(w, h=int(100.0 * (w["cards"] + 3 * w["lessons"]) / top)) for w in d["week"]]
        self.streak.text = ("%s in a row" % state.plural(d["streak"], "day")) if d["streak"] else ""
        self.streak.visible = bool(d["streak"])
        self.s_lessons.text = str(s["lessons_done"])
        self.s_seen.text = str(s["cards_seen"])
        self.s_mastered.text = str(s["mastered"])
        self.tracks_panel.items = d["tracks"]
        self.saved_panel.items = [dict(L, show_track=True) for L in d["saved"]]
        self.no_saved.visible = not d["saved"]

    def _steps(self, d, s):
        """One step on top (due cards before the next lesson), the rest as rows."""
        rows, nxt = [], d["next"]
        n = min(20, d["due"] + d["fresh"])
        cards = ("practice", "due") if n else (("practice", "mixed") if s["cards_seen"] else ("practice", "placement"))
        if n:
            self.now_title.text = "%s ready" % state.plural(n, "card")
            self.now_text.text = "%d due for review, %d new from lessons you finished." % (d["due"], d["fresh"])
            self.now_button.text, self._now = "Review them", cards
        elif nxt:
            self.now_title.text = nxt["title"]
            self.now_text.text = "%s · %s · %d min" % (nxt["track_title"], nxt["level"], nxt["minutes"])
            self.now_button.text, self._now = "Read the next lesson" if s["lessons_done"] else "Read your first lesson", ("lesson", nxt["id"])
        else:
            self.now_title.text = "Every lesson is done"
            self.now_text.text = "Keep the cards fresh with a mixed deck, or live through a decade."
            self.now_button.text, self._now = "Try a mixed deck", cards
        if n and nxt:
            rows.append({"url": router.href("lesson", nxt["id"]), "text": "Next lesson: " + nxt["title"], "side": "%d min" % nxt["minutes"]})
        if not n and nxt:
            rows.append({"url": router.href(*cards), "text": "A mixed deck of cards" if s["cards_seen"] else "Twelve cards that tell you where to start", "side": "Cards"})
        rows.append({"url": "#chart", "text": d["chart"]["q"], "side": "This week's chart"})
        going = simstore.current()
        if going:
            rows.append({"url": "#sim", "text": "Your decade is waiting in year %d" % (len(going["moves"]) + 1), "side": "Simulator"})
        self.also_panel.items = rows

    @handle("now_button", "click")
    def now_button_click(self, **event_args):
        router.go(*self._now)
