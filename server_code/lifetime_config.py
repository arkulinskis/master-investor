"""What lifetime access means in THIS app (Lifetime.py is the same in every app; this file is the app's own).

    APP_NAME   shown on the offer and on the Stripe receipt
    FREE       what everyone gets (shown on the offer, so people see what they keep)
    PAID       what $34 unlocks (shown on the offer); keep each line short
    CAPS       fair-use limits for lifetime buyers per month, e.g. {"scans": 20} (check with Lifetime.within_cap)
    FREE_CAPS  the same limits for free users, e.g. {"scans": 3}
Written by tools/lifetime_rollout.py from APP_MAKER/money/lifetime/plan.json; edit freely afterwards.
"""
APP_NAME = "Master Investor"
FREE = [
    "The Foundations track: 7 lessons with their cards",
    "The compound growth calculator",
    "The placement check",
    "Public lesson pages on the web",
]
PAID = [
    "The full course: every track, lesson and practice deck",
    "All eight calculators, with the crash rehearsal",
    "The Portfolio and risk track exercises",
]
CAPS = {}
FREE_CAPS = {}
