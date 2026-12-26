from anvil import *
import anvil.js
import anvil.server

from ._anvil_designer import SimTemplate
from ... import calc, lifetime, router, simstore, state


def signed(v):
    return ("+" if v > 0 else "") + calc.money(v, 0)


class Sim(SimTemplate):
    """#sim: the behaviour simulator (server: Sim.py works everything out and tells only what is known so far).
    #sim/<era>/<plan>/<moves>/<moods> opens a finished run. The run being played is kept in the browser (simstore)."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        for lab in (self.title, self.year_title, self.end_title):
            state.heading(lab, 1)
        for lab in (self.example_title, self.bill_title):
            state.heading(lab, 2)
        state.live(self.last_line)
        self._plan, self._mood, self._replay = 80, None, False
        self._era: dict = {}  # empty until chosen
        self._run: dict = {}
        self._plans = {100: self.plan_100, 80: self.plan_80, 60: self.plan_60, 40: self.plan_40}
        self._moods = {"w": self.mood_w, "o": self.mood_o, "e": self.mood_e}
        self._moves = {"p": self.move_p, "h": self.move_h, "c": self.move_c, "s": self.move_s}
        for group, fn in ((self._plans, self._plan_click), (self._moods, self._mood_click), (self._moves, self._move_click)):
            for key, b in group.items():
                b.tag.key = key
                b.add_event_handler("click", fn)
        self.eras_panel.add_event_handler("x-era", self._era_click)
        self.runs_panel.add_event_handler("x-gone", self._runs_changed)
        simstore.flush()
        if len(args) == 4 and args[1].isdigit():
            d = state.call("sim_state", args[0], int(args[1]), args[2], args[3])
            if d and d["state"]["done"]:
                self._replay = True
                self._show_end(d["state"])
                return
        self._start_screen()

    def _part(self, which):
        self.start_part.visible = which == "start"
        self.play_part.visible = which == "play"
        self.end_part.visible = which == "end"

    # ---------------------------------------------------------------- choosing
    def _start_screen(self):
        d = anvil.server.call("get_sim")
        self._eras = d["eras"]
        if not self._era or not self._era["open"]:
            seen = {r["era"] for r in d["runs"]}
            self._era = next((e for e in self._eras if e["open"] and e["id"] not in seen), self._eras[0])
        self._draw_eras()
        self._draw_plan()
        ex = d["example"]
        self.example_title.text = "An example: a made-up player ends %s behind their own plan" % calc.money(-ex["diff"], 0)
        self.example_walk.show_run(ex, "Player", "Example player, Decade A, a plan of 80% stocks.")
        self.runs_box.visible = bool(d["runs"])
        self.runs_panel.items = d["runs"]
        now = simstore.current()
        self.resume_button.visible = bool(now)
        if now:
            self.resume_button.text = "Go on with year %d" % (len(now["moves"]) + 1)
        self._part("start")

    def _runs_changed(self, **event_args):
        self._start_screen()

    def _draw_eras(self):
        self.eras_panel.items = [dict(e, on=e["id"] == self._era["id"]) for e in self._eras]

    def _draw_plan(self):
        for k, b in self._plans.items():
            b.role = ["seg", "on"] if k == self._plan else ["seg"]
            state.set_control_attr(b, "aria-pressed", "true" if k == self._plan else "false")

    def _era_click(self, era, **event_args):
        if not era["open"]:
            if not lifetime.gate(era["label"], was_free=True):
                return
            self._start_screen()  # access was bought in the meantime
        self._era = next((e for e in self._eras if e["id"] == era["id"]), era)
        self._draw_eras()

    def _plan_click(self, sender, **event_args):
        self._plan = sender.tag.key
        self._draw_plan()

    @handle("start_button", "click")
    def start_button_click(self, **event_args):
        self._run = {"era": self._era["id"], "plan": self._plan, "moves": "", "moods": ""}
        self._load()

    @handle("resume_button", "click")
    def resume_button_click(self, **event_args):
        self._run = simstore.current() or {}
        if self._run:
            self._load()

    # ---------------------------------------------------------------- playing
    def _load(self):
        r = self._run
        d = state.call("sim_state", r["era"], r["plan"], r["moves"], r["moods"])
        if d is None:
            return False
        s = d["state"]
        if s["done"]:
            simstore.drop()
            self._replay = False
            self._show_end(s)
        else:
            simstore.keep(r)
            self._show_year(s)
        return True

    def _show_year(self, s):
        n = s["played"]
        self._part("play")
        self.year_title.text = "%s, January of year %d of %d" % (s["label"], n + 1, s["years"])
        if n:
            last = s["rows"][-1]
            self.last_line.text = "Last year stocks returned %s and bonds %s. You have %s. Doing nothing would have left you %s." % (
                ("+" if last["stocks"] > 0 else "") + calc.pct(last["stocks"]), ("+" if last["bonds"] > 0 else "") + calc.pct(last["bonds"]),
                calc.money(last["me"], 0), calc.money(last["plan"], 0))
        else:
            self.last_line.text = "You have %s. Your plan: %d%% stocks, %d%% bonds." % (calc.money(s["me"][0], 0), s["plan"], 100 - s["plan"])
        self.news_panel.items = [{"text": t} for t in s["news"]]
        self.voice.text = s["voice"]
        self._mood = None
        self._draw_mood()
        self.play_walk.show_run(s, "Your decisions", "Stacks appear as the years pass.")

    def _draw_mood(self):
        for k, b in self._moods.items():
            b.role = ["seg", "on"] if k == self._mood else ["seg"]
            state.set_control_attr(b, "aria-pressed", "true" if k == self._mood else "false")
        for b in self._moves.values():
            b.enabled = self._mood is not None

    def _mood_click(self, sender, **event_args):
        self._mood = sender.tag.key
        self._draw_mood()

    def _move_click(self, sender, **event_args):
        before = dict(self._run)
        self._run["moves"] += sender.tag.key
        self._run["moods"] += self._mood or "-"
        if not self._load():
            self._run = before
            return
        state.focus(self.mood_w if len(self._run["moves"]) < 10 else self.other_button)
        getattr(self._top(), "scrollIntoView")()

    def _top(self):
        return anvil.js.get_dom_node(self.year_title if len(self._run["moves"]) < 10 else self.end_name)

    @handle("quit_button", "click")
    def quit_button_click(self, **event_args):
        self._start_screen()

    # ---------------------------------------------------------------- the bill
    def _show_end(self, s):
        self._part("end")
        self._run = {k: s[k] for k in ("era", "plan", "moves", "moods")}
        if not self._replay:
            simstore.finished(self._run)
        self.keep_box.visible = not state.me() and not self._replay
        self.end_name.text = "%s was %s" % (s["label"], s["name"])
        d = s["diff"]
        if not s["clicks"]:
            self.end_title.text = "You did nothing, on purpose, for ten years"
        elif d < 0:
            self.end_title.text = "Your decisions cost %s" % calc.money(-d, 0)
        elif d > 0:
            self.end_title.text = "Your decisions added %s" % calc.money(d, 0)
        else:
            self.end_title.text = "Your decisions changed nothing"
        self.end_sub.text = "You paid in %s. You ended with %s. Your plan, left alone, ended with %s." % (
            calc.money(s["paid_in"], 0), calc.money(s["me"][-1], 0), calc.money(s["still"][-1], 0))
        self.end_walk.show_run(s, "Your decisions", "Real US market returns, %d to %d." % (s["first"], s["last"]))
        rows = [{"cells": ["Year", "What you did", "Stocks", "Cost"], "head": True}]
        for c in s["clicks"]:
            rows.append({"cells": [str(c["year"]), c["move_text"] + (" (%s)" % c["mood"] if c["mood"] else ""),
                                   ("+" if c["stocks"] > 0 else "") + calc.pct(c["stocks"]),
                                   calc.money(c["cost"], 0) if c["cost"] >= 0 else "gained " + calc.money(-c["cost"], 0)]})
        rows.append({"cells": ["Total", "", "", calc.money(-d, 0) if d <= 0 else "gained " + calc.money(d, 0)], "mark": 3})
        self.bill_panel.items = rows
        self.bill_box.visible, self.no_clicks.visible = bool(s["clicks"]), not s["clicks"]
        self.mood_panel.items = [{"cells": ["You felt", "Years", "Stocks rose", "Average return"], "head": True}] + [
            {"cells": [m["mood"].capitalize(), str(m["years"]), "%d of %d" % (m["up"], m["years"]), ("+" if m["avg"] > 0 else "") + calc.pct(m["avg"])]} for m in s["by_mood"]]
        self.after.text = s["after"]
        self.facts_panel.items = calc.rows([
            ("Prices over the ten years", "x " + calc.money(s["prices"], 2)),
            ("Your end value in first-year money", calc.money(s["me_real"], 0)),
            ("The plan's end value in first-year money", calc.money(s["still_real"], 0)),
            ("Your worst fall at a year end", calc.pct(s["fall_me"])),
            ("The plan's worst fall at a year end", calc.pct(s["fall_still"]))])
        self.sources_panel.items = [s["data"]] + list(s["sources"])

    def signup_click(self, event):
        router.remember_after("#sim")

    @handle("again_button", "click")
    def again_button_click(self, **event_args):
        self._run = {"era": self._run["era"], "plan": self._run["plan"], "moves": "", "moods": ""}
        router.replace("sim")
        self._load()

    @handle("other_button", "click")
    def other_button_click(self, **event_args):
        router.replace("sim")
        self._era = {}
        self._start_screen()
        getattr(anvil.js.window, "scrollTo")(0, 0)
