from anvil import *
import anvil.server

from ._anvil_designer import LandingTemplate
from ... import lab_data, lifetime, state


# The app's video on the Addanapp YouTube channel (APP_MAKER/youtube/manifest.json), shown in the Watch section.
YT_VIDEO = "3ANAdhvIgfk"
# The step-by-step how-to video (APP_MAKER/youtube/watch_both.py), the second frame in the Watch section.
YT_HOWTO = "dozZd5VyNrg"


class Landing(LandingTemplate):
    """#landing, the front page: the ten-year walk (an example run, computed by Sim.py), how the loop works, the tracks as a
    ledger, three live sample cards, features, FAQ. Static copy is in the template; the counts come from the server."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.dom_nodes["yt_cover"].addEventListener("click", self._play)
        self.dom_nodes["yt_cover_howto"].addEventListener("click", self._play_howto)
        me = state.me()
        self.guest_cta.visible = not me
        self.member_cta.visible = bool(me)
        d = anvil.server.call("get_learn")
        t = d["totals"]
        self.proof.text = "%d lessons · %d questions to test yourself · beginner to pro · free" % (t["lessons"], t["cards"])
        self.ledger_panel.items = d["tracks"]
        self.lab_panel.items = lab_data.ROWS
        ex = d["walk"]
        self.walk.show_run(ex, "Their decisions", "An example: a made-up player in a real US decade, dividends in, before fees and taxes.")
        if lifetime.gate_on():
            self.price_line.text = "Four more decades, four more cases and the club leader pack come with lifetime access: $%g, once, no subscription." % lifetime.status()["price"]
            self.price_line.visible = True
        self.sum_lessons.text = str(t["lessons"])
        self.sum_cards.text = str(t["cards"])
        self.cards_panel.items = [dict(c, show_lesson=True) for c in d["samples"]]

    def _play(self, event):
        """Swap the video's cover for YouTube's player (privacy-enhanced); nothing loads from YouTube before this click."""
        self.dom_nodes["yt_frame"].innerHTML = (
            '<iframe src="https://www.youtube-nocookie.com/embed/' + YT_VIDEO + '?autoplay=1&rel=0&playsinline=1" '
            'title="Master Investor video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'referrerpolicy="strict-origin-when-cross-origin"></iframe>')


    def _play_howto(self, event):
        """Swap the how-to video's cover for YouTube's player (privacy-enhanced); nothing loads from YouTube before this click."""
        self.dom_nodes["yt_frame_howto"].innerHTML = (
            '<iframe src="https://www.youtube-nocookie.com/embed/' + YT_HOWTO + '?autoplay=1&rel=0&playsinline=1" '
            'title="Master Investor how-to video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'referrerpolicy="strict-origin-when-cross-origin"></iframe>')