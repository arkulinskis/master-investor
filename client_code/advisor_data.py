"""Questions for a first meeting with an adviser (#advisor). Written for this app; no firm is named or recommended.
(id, question, what a clear answer has in it). Check the four register links once a year
(the two Canadian sites refuse scripts, so open them in a browser)."""
ASK: list = [
    {"title": "Who are you, and who checks you?", "items": [
        ("registered", "What are you registered as, with whom, and for what exactly?", "A category and a regulator you can look up yourself, today. The registers are at the bottom of this page."),
        ("discipline", "Has a regulator or a client ever taken action against you?", "A plain yes or no. Compare it with the register."),
        ("duty", "Do you have to put my interest first, always, and will you write that down?", "A yes in writing. If it is \"only for part of what I do\", ask which part.")]},
    {"title": "How are you paid?", "items": [
        ("paid", "What will I pay you in the first year, in money, with everything included?", "One amount in dollars, next to the percentage."),
        ("commission", "Does anyone else pay you if I choose one product over another?", "Commissions, bonuses and house products, named. \"Don't worry about that\" is no answer."),
        ("fundcost", "What do the products you would use cost inside, a year?", "A percentage per product. Put your total into the Fee microscope afterwards."),
        ("leave", "What does it cost me to leave after two years?", "Exit charges, transfer fees, and how long it takes.")]},
    {"title": "How do you work?", "items": [
        ("holding", "Where is my money held, and in whose name?", "A separate custodian, an account in your name, and statements straight from there."),
        ("why", "Why this and not the cheapest broad fund?", "A reason you can repeat to a friend. It may be a good one: tax, planning, someone who keeps you calm."),
        ("fall", "What will you do, and what will you tell me, when my account is down 30%?", "Something agreed before it happens. \"We get out in time\" is not something anyone can promise."),
        ("compare", "What will we compare my results with?", "A named index or mix, after costs, chosen now and not later."),
        ("reach", "How often do we talk, and who answers if you are away?", "A number of meetings, and a name.")]},
    {"title": "About me", "items": [
        ("understand", "What do you need to know about me before you suggest anything?", "Income, debts, savings, when the money is needed, tax, family. A suggestion before those questions came too early."),
        ("nothing", "What happens if I do nothing for a month?", "Usually: nothing much. Hurry belongs to the seller, not to you.")]},
]
REGISTERS: list = [
    {"label": "Canada: National Registration Search (Canadian Securities Administrators)", "url": "https://info.securities-administrators.ca/nrsmobile/nrssearch.aspx"},
    {"label": "Canada: Canadian Investment Regulatory Organization", "url": "https://www.ciro.ca/"},
    {"label": "United States: Investment Adviser Public Disclosure (SEC)", "url": "https://adviserinfo.sec.gov/"},
    {"label": "United States: BrokerCheck (FINRA)", "url": "https://brokercheck.finra.org/"},
]
