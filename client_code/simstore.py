"""The simulator run in this browser: the one being played (so a reload goes on) and a finished one waiting for an account.

    simstore.current() / keep(run) / drop()     run = {"era", "plan", "moves", "moods"}
    simstore.finished(run)                      save to the account now, or keep it here until the person signs in
    simstore.flush()                            after sign-in: send the waiting run; True if one was saved
"""
import json

from . import state

NOW, WAITING = "mi.sim", "mi.sim.waiting"


def _get(key):
    v = state.store_get(key)
    try:
        d = json.loads(v) if isinstance(v, str) and v else None
    except ValueError:
        return None
    return d if isinstance(d, dict) and {"era", "plan", "moves", "moods"} <= set(d) else None


def current():
    return _get(NOW)


def keep(run):
    state.store_set(NOW, json.dumps({k: run[k] for k in ("era", "plan", "moves", "moods")}))


def drop():
    state.store_set(NOW, "")


def waiting():
    return _get(WAITING)


def finished(run):
    if not state.me():
        state.store_set(WAITING, json.dumps({k: run[k] for k in ("era", "plan", "moves", "moods")}))
        return False
    r = state.call("sim_save", run["era"], run["plan"], run["moves"], run["moods"])
    return bool(r)


def flush():
    run = waiting() if state.me() else None
    if not run:
        return False
    r = state.call_quiet("sim_save", run["era"], run["plan"], run["moves"], run["moods"])
    if r is None:
        return False  # offline: try again next time
    state.store_set(WAITING, "")
    return bool(r.get("ok"))
