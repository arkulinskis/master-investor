"""Canadian accounts: TFSA, RRSP and FHSA as general rules, from the Canada Revenue Agency's own pages.

CHECKED is the day the pages were opened. Every amount carries its tax year and its page. To refresh (each November,
when the CRA publishes the new year): open every URL in PAGES again, change LIMITS / ROWS, then CHECKED.
General information about rules, not tax advice."""
CHECKED = "2026-12-26"
CRA = "https://www.canada.ca/en/revenue-agency/services/tax/"
_T = CRA + "individuals/topics/"
PAGES = {
    "limits": {"label": "CRA: MP, DB, RRSP, DPSP, ALDA, TFSA limits, YMPE and the YAMPE", "url": CRA + "registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html"},
    "tfsa_room": {"label": "CRA: Calculate your TFSA contribution room", "url": _T + "tax-free-savings-account/contributing/calculate-room.html"},
    "tfsa_open": {"label": "CRA: Opening a TFSA", "url": _T + "tax-free-savings-account/opening.html"},
    "tfsa_out": {"label": "CRA: Withdrawing from your TFSA", "url": _T + "tax-free-savings-account/withdraw.html"},
    "rrsp": {"label": "CRA: How contributions affect your RRSP deduction limit", "url": _T + "rrsps-related-plans/contributing-a-rrsp-prpp/contributions-affect-your-rrsp-prpp-deduction-limit.html"},
    "hbp": {"label": "CRA: The Home Buyers' Plan", "url": _T + "rrsps-related-plans/what-home-buyers-plan.html"},
    "fhsa_open": {"label": "CRA: Opening your FHSA", "url": _T + "first-home-savings-account/opening-your-fhsas.html"},
    "fhsa_in": {"label": "CRA: Participating in your FHSA", "url": _T + "first-home-savings-account/contributing-your-fhsa.html"},
    "fhsa_deduct": {"label": "CRA: Tax deductions for FHSA contributions", "url": _T + "first-home-savings-account/tax-deductions-fhsa-contributions.html"},
    "fhsa_out": {"label": "CRA: Withdrawals and transfers out of your FHSA", "url": _T + "first-home-savings-account/withdrawals-transfers-out-your-fhsas.html"},
    "fhsa_def": {"label": "CRA: Definitions for FHSAs", "url": _T + "first-home-savings-account/definitions.html"},
}
# TFSA dollar limit by calendar year (CRA table, page dated 2026-12-01)
TFSA = {2009: 5000, 2010: 5000, 2011: 5000, 2012: 5000, 2013: 5500, 2014: 5500, 2015: 10000, 2016: 5500, 2017: 5500, 2018: 5500,
        2019: 6000, 2020: 6000, 2021: 6000, 2022: 6000, 2023: 6500, 2024: 7000, 2025: 7000, 2026: 7000, 2027: 7500}
RRSP = {2024: 31560, 2025: 32490, 2026: 33810, 2027: 35390, 2028: 36390}
FHSA_YEAR, FHSA_LIFE, HBP = 8000, 40000, 60000

# The comparison: (what, TFSA, RRSP, FHSA, pages)
ROWS = [
    ("Made for", "Any saving goal", "Retirement", "A first home", ["tfsa_open", "rrsp", "fhsa_open"]),
    ("Money going in", "Already taxed, no deduction", "Can be deducted from income", "Can be deducted from income", ["rrsp", "fhsa_deduct"]),
    ("Money coming out", "Not taxed", "Taxed as income (some plans, such as the Home Buyers' Plan, are exceptions)", "Not taxed for a qualifying first home, otherwise taxed as income", ["tfsa_out", "hbp", "fhsa_out"]),
    ("New room, tax year 2026", "$7,000", "18% of 2025 earned income, at most $33,810, less any pension adjustment", "$8,000 in the year you open the first one", ["limits", "rrsp", "fhsa_in"]),
    ("New room, tax year 2027", "$7,500", "18% of 2026 earned income, at most $35,390, less any pension adjustment", "$8,000, plus at most $8,000 carried forward", ["limits", "rrsp", "fhsa_in"]),
    ("Unused room", "Carries forward without an end date", "Carries forward", "At most $8,000 carries forward, and only once an FHSA is open", ["tfsa_room", "rrsp", "fhsa_in"]),
    ("Lifetime limit", "None beyond the yearly room", "None beyond the yearly room", "$40,000", ["fhsa_def"]),
    ("After a withdrawal", "The room comes back on January 1 of the next year", "The formula for new room adds nothing back for withdrawals", "A qualifying withdrawal starts the end: the account runs to December 31 of the following year", ["tfsa_out", "rrsp", "fhsa_def"]),
    ("Putting in too much", "1% tax a month on the excess", "1% tax a month on what is more than $2,000 over", "1% tax a month on the excess", ["tfsa_out", "rrsp", "fhsa_in"]),
    ("Who and until when", "Resident of Canada, 18 or older (19 in some provinces to open one)", "Until December 31 of the year you turn 71", "First-time home buyer, 18 or 19 to 71, for at most about 15 years", ["tfsa_open", "rrsp", "fhsa_open", "fhsa_def"]),
]

ITEMS: list = [
    {"id": "tfsa-out", "q": "Tax year 2026. Someone with no TFSA room left takes out $3,000 in June and wants to put it back in September. What is the general rule?",
     "options": ["Fine, the room came back in June", "That is an over-contribution: the room comes back on January 1, 2027", "Fine, as long as it is the same account"], "right": 1,
     "answer": "The $3,000 of room comes back on January 1 of the next year. Putting it back earlier without other room is taxed at 1% a month on the excess.",
     "why": "This is one of the most common ways to over-contribute. A direct transfer between two TFSAs is a different thing.", "pages": ["tfsa_out", "tfsa_room"]},
    {"id": "tfsa-loss", "q": "A TFSA of $20,000 falls to $12,000 and is then emptied. How much room comes back next January?",
     "options": ["$20,000", "$8,000", "$12,000"], "right": 2,
     "answer": "$12,000: the amount taken out, not the amount once put in.",
     "why": "It works the other way too: if the account had grown to $30,000, taking it all out would give back $30,000 of room.", "pages": ["tfsa_room", "tfsa_out"]},
    {"id": "rrsp-room", "q": "Earned income in 2026 is $80,000, no workplace pension, no unused room. What is the new RRSP room for tax year 2027?",
     "options": ["$14,400", "$35,390", "$8,000"], "right": 0,
     "answer": "18% x $80,000 = $14,400. The dollar limit of $35,390 matters only from an income of about $196,600 ($35,390 / 0.18).",
     "why": "Room is built from the earned income of the year before, which is mostly pay for work. A workplace pension lowers it.", "pages": ["rrsp", "limits"]},
    {"id": "rrsp-refund", "q": "Someone in a 30% tax bracket puts $5,000 into an RRSP and gets $1,500 back. Is that a gift?",
     "options": ["Yes, free money", "No, tax is due when the money comes out", "Only if it is spent on a home"], "right": 1,
     "answer": "It is tax put off. Withdrawals are taxed as income later, at the rate of that time.",
     "why": "If the tax rate is the same going in and coming out, an RRSP and a TFSA end equal per after-tax dollar. A lower rate later favours the RRSP, a higher one the TFSA.", "pages": ["rrsp"]},
    {"id": "fhsa-start", "q": "Someone could have opened an FHSA in 2024 and opens the first one in 2026. How much room is there in 2026?",
     "options": ["$24,000", "$16,000", "$8,000"], "right": 2,
     "answer": "$8,000. Room starts in the year the first FHSA is opened. Years without an account add nothing.",
     "why": "This is where it differs from the TFSA, whose room builds up from the year you turn 18 even without an account.", "pages": ["fhsa_in", "tfsa_open"]},
    {"id": "fhsa-60", "q": "A payment into an FHSA in February 2027: can it lower the taxes of 2026, like an RRSP payment can?",
     "options": ["Yes, within the first 60 days", "No, not for FHSAs", "Only half of it"], "right": 1,
     "answer": "No. The first-60-days rule is for RRSPs. An FHSA payment counts for the calendar year it is made in, and can be deducted that year or later.",
     "why": "The RRSP deadline for tax year 2026 is March 1, 2027.", "pages": ["fhsa_deduct", "rrsp"]},
    {"id": "fhsa-nohome", "q": "The first home never happens. What can generally be done with an FHSA before it must close?",
     "options": ["The money is lost", "Move it to an RRSP or RRIF without tax", "Move it to a TFSA without tax"], "right": 1,
     "answer": "A direct transfer to your own RRSP or RRIF is generally free of tax, if there is no excess in the FHSA. Moving it to a TFSA counts as a taxable withdrawal.",
     "why": "The tax then comes later, when the money leaves the RRSP. The transfer has to go directly between the institutions.", "pages": ["fhsa_out"]},
    {"id": "both-home", "q": "Tax year 2026. Can one person use the FHSA and the Home Buyers' Plan of the RRSP for the same home?",
     "options": ["No, one or the other", "Yes, if the conditions of both are met", "Only a couple can"], "right": 1,
     "answer": "Yes. The Home Buyers' Plan lets up to $60,000 out of an RRSP, to be paid back over 15 years. The FHSA withdrawal never has to be paid back.",
     "why": "Each has its own conditions on the day of the withdrawal, so both CRA pages are worth reading before the first dollar moves.", "pages": ["hbp", "fhsa_out"]},
]
for _x in ITEMS:
    _x["sources"] = [PAGES[k] for k in _x["pages"]]


def tfsa_room(first_year, year, contributed, withdrawn_before):
    """General rule for someone resident in Canada the whole time: all limits from the first year on, minus everything
    put in, plus everything taken out in earlier years. None if the CRA has not published that year."""
    if first_year > year or year not in TFSA:
        return None
    total = sum(v for y, v in TFSA.items() if max(first_year, 2009) <= y <= year)
    return {"limits": total, "room": total - contributed + withdrawn_before}
