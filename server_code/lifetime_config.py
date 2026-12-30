"""What lifetime access means in THIS app (Lifetime.py is the same in every app; this file is the app's own).

    APP_NAME   shown on the offer and on the Stripe receipt
    FREE       what everyone gets (shown on the offer, so people see what they keep)
    PAID       what the one-time price unlocks (shown on the offer); keep each line short
    PRICE      the one-time price in US dollars
    CAPS       fair-use limits for lifetime buyers per month, e.g. {"scans": 20} (check with Lifetime.within_cap)
    FREE_CAPS  the same limits for free users, e.g. {"scans": 3}
Written by tools/lifetime_rollout.py from APP_MAKER/money/lifetime/plan.json; edit freely afterwards.
"""
APP_NAME = "Master Investor"
FREE = [
    "Every lesson, card, calculator and the library",
    "Two simulator decades and four backtest cases",
    "The fund page, the charts, the myth cards and the Canadian accounts",
    "The whole club plan, with leader notes for weeks 1 and 2",
]
PAID = [
    "145 recordings: the course read aloud, 10 hours",
    "Four more decades to live through, from 1929 to 1998",
    "Four more backtest cases with their code",
    "The club leader pack: notes and handouts for weeks 3 to 6",
]
PRICE = 29
CAPS = {}
FREE_CAPS = {}
