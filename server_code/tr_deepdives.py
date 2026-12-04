"""Track: Advanced deep dives. Content for Master Investor (see tools/CONTENT_BRIEF.md)."""

TRACK = {
    "id": "deepdives",
    "title": "Advanced deep dives",
    "level": "Advanced",
    "blurb": "Options Greeks and spreads, earnings calls, stress tests, the statistics of backtest overfitting, and a "
             "capstone case that takes one company from its filings to a full decision framework.",
    "lessons": [
        {
            "id": "options-greeks",
            "title": "Options in depth: the Greeks at work",
            "level": "Advanced",
            "minutes": 10,
            "summary": "How delta, gamma, theta and vega behave in a real position, how to add them up across contracts, and what delta hedging does.",
            "body": """
The options lesson named the Greeks. This one puts them to work. Each Greek answers one question: if one input
changes a little and everything else stays the same, how much does the option price move? They come from a pricing
model, so the Options Clearing Corporation's own education material calls them theoretical measures: real prices
may not follow them exactly, especially in big, fast moves.

### Delta: hedge ratio and rough odds

Delta is the price change of the option for a 1 move in the stock. A call with delta 0.50 gains about 0.50 per
share when the stock rises by 1. Two practical readings follow:

- **Hedge ratio**: one call contract (100 shares) with delta 0.50 behaves like 50 shares. Selling 50 shares makes
  the combination **delta-neutral** for small moves.
- **Rough odds**: traders often read delta as a loose estimate of the chance the option finishes in the money. A
  0.25 delta call is roughly a one-in-four shot. It is a rule of thumb, not an exact probability.

### Gamma and theta: the trade-off

**Gamma** is how much delta changes for a 1 move. It is largest for at-the-money options close to expiry, which is
why short-dated options can swing from nearly worthless to valuable in a day. Owning options gives you positive
gamma: your delta grows when you are right and shrinks when you are wrong. You pay for that with **theta**, the
daily loss of time value. Theta is counted per calendar day, weekends included, and it accelerates in the last
weeks. Long options trade gamma for theta; short options collect theta and carry gamma risk.

### Vega and implied volatility

**Vega** is the price change for a 1 point move in implied volatility. Longer-dated options have more vega. A
long option can lose money even when the stock does nothing, simply because the market's expected volatility falls.

### Position Greeks

For a whole position, add each Greek across every leg, multiplying by the number of contracts and the contract
size (usually 100):

`Position delta = sum of (contracts x 100 x delta) + shares held`

The same rule works for gamma, theta and vega. A short option enters with the opposite sign.

### Delta hedging

A market maker who sells options usually hedges delta with shares and adjusts as the stock moves. The hedge removes
direction for small moves, but gamma means the hedge goes stale and must be rebalanced. Whether this makes money
depends on whether the stock moves more or less than the implied volatility priced in.

> Common mistake: reading a single Greek alone. A cheap, low-delta option can still lose most of its value to
> theta and a fall in implied volatility.
""",
            "example": {"title": "Worked example: 10 calls, a delta hedge and one day of risk", "body": """
A stock trades at 100. You own **10 call contracts**, strike 100, 30 days to expiry. The model shows per share:
delta 0.52, gamma 0.04, theta -0.08 per day, vega 0.11.

1. **Position delta**: 10 x 100 x 0.52 = **520**. The calls behave like 520 shares.
2. **Hedge**: sell 520 shares. Net delta = 520 - 520 = 0.
3. **The stock jumps to 102.** Option gain per share, using delta plus the gamma term:
   0.52 x 2 + 0.5 x 0.04 x 2^2 = 1.04 + 0.08 = **1.12**. On 1,000 shares of exposure: **+1,120**.
4. **Hedge result**: short 520 shares x 2 = **-1,040**.
5. **Net**: 1,120 - 1,040 = **+80**. That is the gamma gain: the calls gained faster than the hedge lost.
6. **New delta**: about 0.52 + 0.04 x 2 = 0.60, so the calls now act like 600 shares. To be neutral again you
   sell 80 more shares.
7. **The cost of waiting**: one calendar day of theta is -0.08 x 1,000 = **-80**.

So a 2 point move in one day roughly pays for one day of time decay. If implied volatility also rose by 2 points,
vega would add 0.11 x 2 x 1,000 = **+220**. All of these are model estimates for small changes.
"""},
            "example2": {"title": "Worked example: Greeks of a covered call", "body": """
You hold **300 shares** (delta +300) and sell **5 calls** with delta 0.40 and theta -0.05 per share per day.

- Calls' delta: 5 x 100 x 0.40 = 200, short, so **-200**.
- Position delta: 300 - 200 = **+100**. You now behave like an owner of 100 shares, not 300.
- Theta: the short calls earn 0.05 x 500 = **+25 a day** if nothing else changes.

The trade-off is visible in the numbers: less upside exposure in return for daily time decay in your favour.
"""},
            "terms": [
                ("Gamma", "How much an option's delta changes for a 1 move in the underlying; highest for at-the-money options near expiry."),
                ("Vega", "How much an option's price changes for a 1 point change in implied volatility."),
                ("Delta-neutral", "A position whose total delta is about zero, so small moves in the underlying barely change its value."),
                ("Position Greeks", "The Greeks of a whole position: each leg's Greek times contracts times contract size, added up."),
                ("Delta hedging", "Holding shares against options so the combined delta is near zero, and adjusting as delta changes."),
            ],
            "cards": [
                ("You own 4 put contracts with delta -0.35. What is the position delta?", "4 x 100 x -0.35 = -140. The position behaves like being short 140 shares for small moves."),
                ("What does gamma measure, and where is it largest?", "How fast delta changes for a 1 move in the underlying. It is largest for at-the-money options close to expiry."),
                ("Why do long options have negative theta?", "Their time value melts away as expiry approaches, so each calendar day, all else equal, takes value off the price."),
                ("A call has vega 0.15. Implied volatility falls 4 points. Roughly what happens to its price?", "It falls by about 0.15 x 4 = 0.60 per share, even if the stock price does not move."),
                ("How can delta be read as rough odds?", "Traders treat delta as a loose estimate of the chance an option finishes in the money: a 0.30 delta call is roughly a 30% shot. It is a rule of thumb, not an exact probability."),
                ("You are long 10 calls with delta 0.45. How many shares do you sell to be delta-neutral?", "10 x 100 x 0.45 = 450 shares."),
                ("Why does a delta hedge need rebalancing?", "Gamma changes delta as the stock moves, so the number of shares that made the position neutral is soon wrong."),
                ("Owning options means positive gamma. What do you pay for it?", "Theta: the daily time decay. Long options trade gamma (gains that speed up when you are right) for steady decay."),
                ("True or false: the Greeks tell you exactly how an option price will move.", "False. They are model estimates for small changes with everything else held still; big jumps and volatility shifts can differ a lot."),
            ],
            "calc": "options",
            "links": [("Options Industry Council: education", "https://www.optionseducation.org/")],
        },
        {
            "id": "option-strategies",
            "title": "Spreads, implied volatility and assignment",
            "level": "Advanced",
            "minutes": 10,
            "summary": "How vertical spreads and iron condors cap risk, why implied volatility collapses after earnings, and when an option gets assigned early.",
            "body": """
Single options are blunt. Combining them lets you shape the payoff: cap the loss, cap the gain, or bet on how much
a stock moves rather than which way. In the US, brokers must give you the disclosure document "Characteristics
and Risks of Standardized Options" before you can trade options; it is worth reading in full.

### Vertical spreads

A **vertical spread** buys one option and sells another of the same type and expiry at a different strike.

- **Bull call spread**: buy a lower-strike call, sell a higher-strike call. You pay a net debit.
- **Bear put spread**: buy a higher-strike put, sell a lower-strike put.

For a debit spread, per share:

`Max loss = net debit`

`Max gain = strike width - net debit`

The sold option pays for part of the bought one, so the spread costs less, but it also gives up gains beyond the
second strike.

### Iron condor

An **iron condor** sells an out-of-the-money put spread and an out-of-the-money call spread at once. You collect a
credit and keep it if the stock stays between the short strikes. Max gain is the credit; max loss is the width of
one spread minus the credit. It is a bet that the stock moves less than the market expects.

### Implied versus realised volatility

Implied volatility is the volatility priced into options. **Realised volatility** is how much the stock actually
moves. Option buyers profit, roughly, when realised beats implied; sellers when it falls short. Before an earnings
report, implied volatility rises because a big move is possible. Once the news is out, it usually drops sharply:
the **IV crush**. A buyer can be right about the direction and still lose.

### Early assignment

US stock options are mostly American style: the holder may exercise any day before expiry. If you are short an
option, you can be assigned without warning. The classic case: a short in-the-money call just before the
ex-dividend date, when the dividend is larger than the call's remaining time value, so the holder exercises to
collect the dividend.

### Cash-secured puts

Selling a put while holding enough cash to buy the shares at the strike is a **cash-secured put**. If assigned, you
buy at the strike minus the premium you received. The risk is close to owning the shares: if the stock collapses,
you still buy at the strike.

> Rule of thumb: before any multi-leg trade, write down the max gain, max loss and break-even. If you cannot, you
> do not understand the position yet.
""",
            "example": {"title": "Worked example: a bull call spread and a bear put spread", "body": """
A stock trades at 50. Prices per share (illustrative):

**Bull call spread**: buy the 50 call for 3.20, sell the 55 call for 1.20.

1. Net debit: 3.20 - 1.20 = **2.00**, so 200 per spread (x 100).
2. Max loss: the debit, **200**, if the stock ends at 50 or below.
3. Max gain: (55 - 50) - 2.00 = 3.00 per share = **300**, if the stock ends at 55 or above.
4. Break-even: 50 + 2.00 = **52**.
5. Reward to risk: 300 / 200 = 1.5.

Compare buying the 50 call alone for 3.20: break-even 53.20 and unlimited upside, but 320 at risk.

**Bear put spread**: buy the 50 put for 2.80, sell the 45 put for 1.00.

1. Net debit: 2.80 - 1.00 = **1.80** (180).
2. Max gain: (50 - 45) - 1.80 = **3.20** per share (320), at 45 or below.
3. Max loss: **180**, at 50 or above.
4. Break-even: 50 - 1.80 = **48.20**.

Both spreads cost less than the single option and have a known worst case, in exchange for a capped best case.
"""},
            "example2": {"title": "Worked example: IV crush on an earnings straddle", "body": """
A stock trades at 80 the day before earnings. The 80 call and 80 put together (a straddle) cost **6.40**, so the
market prices a move of about 6.40 / 80 = **8%** either way.

The stock rises 5% to **84**. Implied volatility collapses after the report. The 80 call is now worth about 4.30
(4 intrinsic plus a little time value) and the put about 0.30 (illustrative prices).

- Straddle value: 4.30 + 0.30 = **4.60**.
- Result: 4.60 - 6.40 = **-1.80** per share, or -180 per straddle.

The stock moved, but less than the 8% priced in, and the volatility premium vanished.
"""},
            "terms": [
                ("Vertical spread", "Buying one option and selling another of the same type and expiry at a different strike, to cap cost and payoff."),
                ("Iron condor", "Selling an out-of-the-money put spread and call spread together; it profits if the stock stays in a range."),
                ("Realised volatility", "How much an asset's price actually moved over a period, measured from its returns."),
                ("IV crush", "The sharp fall in implied volatility after an expected event such as earnings, which cuts option prices."),
                ("Early assignment", "Being made to fulfil a short American-style option before expiry because the holder exercised it."),
                ("Cash-secured put", "Selling a put while holding enough cash to buy the shares at the strike if assigned."),
            ],
            "cards": [
                ("Buy the 100 call for 5, sell the 110 call for 2. What are the max loss, max gain and break-even per share?", "Net debit 3, so max loss 3. Max gain (110 - 100) - 3 = 7. Break-even 100 + 3 = 103."),
                ("Why would someone use a bull call spread instead of buying a call?", "It costs less and lowers the break-even, because the sold call pays for part of the bought one. The price is giving up gains above the higher strike."),
                ("What is an iron condor a bet on?", "That the stock stays between the two short strikes, in other words moves less than the market expects. Max gain is the credit; max loss is one spread's width minus the credit."),
                ("An iron condor uses 5-wide spreads and collects 1.40. What is the max loss per share?", "5 - 1.40 = 3.60 per share, or 360 per condor."),
                ("What is IV crush and when does it happen?", "A sharp fall in implied volatility once an expected event such as an earnings report has passed. It lowers option prices even if the stock moves."),
                ("When is a short call most at risk of early assignment?", "When it is in the money just before an ex-dividend date and the dividend is larger than the call's remaining time value."),
                ("You sell a 45 put for 1.50 and are assigned. What is your effective purchase price?", "45 - 1.50 = 43.50 per share. You buy at the strike, cushioned by the premium."),
                ("Which document must a US broker give you before you trade options?", "Characteristics and Risks of Standardized Options, the options disclosure document."),
                ("True or false: if you are right about the direction before earnings, a long straddle or call will profit.", "False. If the move is smaller than the one priced in, the fall in implied volatility after the report can still produce a loss."),
            ],
            "calc": "options",
            "links": [("OCC: Characteristics and Risks of Standardized Options", "https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document")],
        },
        {
            "id": "earnings-calls",
            "title": "Reading earnings releases and calls",
            "level": "Intermediate",
            "minutes": 9,
            "summary": "Where results are published, how adjusted profit differs from reported profit, how to judge a beat or miss, and what to listen for on the call.",
            "body": """
Four times a year a listed company reports results. In the US the press release is usually furnished to the SEC on
a **Form 8-K under Item 2.02** (results of operations), with the release attached as an exhibit, often an hour or so
before a conference call. The full statements and notes come later in the 10-Q (quarterly) or 10-K (annual).
Other countries have similar rules: in the UK and EU, results go out through official regulatory announcement
services.

### Fair disclosure

**Regulation FD** in the US says that when a company shares material non-public information with analysts or
investors, it must share it with the public at the same time. That is why calls are open to everyone and why
management will not give a fund manager a private preview of the numbers.

### Reported versus adjusted

The headline figures are often **non-GAAP** (adjusted) measures: profit before items such as stock-based
compensation, restructuring charges or amortisation of acquired intangibles. US rules require a reconciliation to
the nearest GAAP figure in the release. Read it every time.

`Adjustment share = (adjusted profit - reported profit) / adjusted profit`

A small, stable gap is normal. A gap that grows each year, or "one-off" charges that appear every quarter, means
the adjusted figure flatters the business.

### Beat or miss against what?

Results are judged against two yardsticks: the company's own guidance and the analysts' consensus. A share can fall
on a "beat" if next quarter's guidance comes in below consensus, because the price already reflected expectations.
Compare the quality of a beat too: revenue growth and margins tell you more than earnings per share, which can be
lifted by buybacks or a lower tax rate.

### Listening to the call

The prepared remarks are rehearsed. The question and answer session is where the information is. A short checklist:

1. Did they repeat last quarter's targets, or quietly drop one?
2. Which numbers did analysts push on, and were the answers direct?
3. What changed in the words used about demand, pricing and costs?
4. Does cash flow match profit?

> Common mistake: trading on the headline adjusted EPS without reading the reconciliation and the guidance. The
> story is usually in what changed, not in the beat.
""",
            "example": {"title": "Worked example: one quarter at Brindle Foods (a fictional company)", "body": """
Brindle Foods reports a quarter. Figures in millions.

- Revenue **412**, against 380 a year ago. Guidance was 400 to 410; consensus was 408.
- Gross profit 165. Reported (GAAP) operating income **41**.
- Adjusted operating income **58**, after adding back stock-based compensation 9, restructuring 6 and amortisation
  of acquired intangibles 2.

1. **Growth**: (412 - 380) / 380 = **8.4%**.
2. **Against yardsticks**: 412 is above the top of guidance (410) and above consensus (408): a revenue beat.
3. **Gross margin**: 165 / 412 = **40.0%**.
4. **Operating margins**: reported 41 / 412 = **10.0%**; adjusted 58 / 412 = **14.1%**.
5. **Reconciliation check**: 41 + 9 + 6 + 2 = 58. It adds up.
6. **Adjustment share**: (58 - 41) / 58 = **29%** of adjusted profit comes from add-backs.
7. **Pattern**: restructuring charges also appeared in three of the last four quarters, so they look recurring, not
   one-off.
8. **Guidance**: next quarter is guided at 405 to 415 while consensus was 425.

Reading: a revenue beat, but nearly a third of the adjusted profit is add-backs, a "one-off" that keeps recurring,
and guidance below expectations. The headline and the substance point in different directions.
"""},
            "example2": {"title": "Worked example: an EPS beat made by a buyback", "body": """
A fictional company earns net income of **50 million** in both years. Over the year it buys back shares, cutting the
average count from **100 million** to **95 million**.

- Last year EPS: 50 / 100 = **0.50**.
- This year EPS: 50 / 95 = **0.526**.
- EPS growth: 0.526 / 0.50 - 1 = **5.3%**, with zero growth in profit.

A buyback can be sensible, but this EPS growth says nothing about the business getting better.
"""},
            "terms": [
                ("Earnings release", "The company's announcement of quarterly or annual results; in the US usually furnished on Form 8-K, Item 2.02."),
                ("Regulation FD", "The US fair disclosure rule: material information shared with some investors must be made public at the same time."),
                ("Non-GAAP measure", "An adjusted figure such as adjusted EPS that leaves out items under the accounting rules; it must be reconciled to GAAP."),
                ("Earnings surprise", "The gap between reported results and the consensus forecast, a beat if above and a miss if below."),
                ("Earnings call", "The conference call after results where management presents and then answers analysts' questions."),
            ],
            "cards": [
                ("Where does a US company usually publish its quarterly earnings release with the SEC?", "On a Form 8-K under Item 2.02 (results of operations), with the press release attached as an exhibit. The full statements follow in the 10-Q or 10-K."),
                ("What does Regulation FD require?", "If a company shares material non-public information with analysts or investors, it must make it public at the same time, not give anyone a private preview."),
                ("Reported operating income is 60 and adjusted is 80. What share of adjusted profit comes from add-backs?", "(80 - 60) / 80 = 25%."),
                ("Why read the non-GAAP reconciliation?", "It shows exactly which costs were left out of the adjusted figure. Recurring 'one-off' charges or a growing gap mean the adjusted number flatters the business."),
                ("A company beats consensus EPS but its shares fall 8%. Give a common reason.", "Guidance for the next period came in below consensus, or the beat came from low-quality sources such as a lower tax rate or buybacks rather than sales and margins."),
                ("Net income is flat at 30 million while the share count falls from 60 to 57 million. What happens to EPS?", "EPS rises from 0.50 to about 0.526, roughly 5.3%, with no growth in profit."),
                ("Which part of an earnings call usually carries the most information, and why?", "The question and answer session, because the prepared remarks are rehearsed while analysts' questions probe the weak spots."),
                ("Name two yardsticks that results are judged against.", "The company's own guidance and the analysts' consensus forecast."),
                ("True or false: a big beat on adjusted EPS shows the business is improving.", "False. It could come from add-backs, buybacks or a lower tax rate. Check revenue growth, margins, cash flow and guidance."),
            ],
            "calc": None,
            "links": [("Investor.gov: how to read an 8-K", "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/how-read-8")],
        },
        {
            "id": "stress-tests",
            "title": "Stress tests, correlation and risk limits",
            "level": "Advanced",
            "minutes": 9,
            "summary": "How to test a portfolio against real and imagined crises, why diversification shrinks when you need it, and how limits keep losses survivable.",
            "body": """
Volatility and value at risk describe ordinary days. A **stress test** asks a blunter question: what happens to this
portfolio in a specific bad scenario? Banks are required to run them; any investor can run a simple version in a
spreadsheet.

### Historical and hypothetical scenarios

- **Historical scenario**: replay a real episode. For example, in 2008 the S&P 500 with dividends returned -36.55%
  while 10-year US Treasury bonds returned +20.10% (Damodaran's data, the same series the crash rehearsal uses).
- **Hypothetical scenario**: invent a plausible shock that history has not served up in your data, such as stocks
  and bonds falling together during an inflation scare, or your largest holding halving overnight.

Use both. History is real but will not repeat exactly; hypotheticals cover what your data has never seen.

### Correlation in a crisis

Diversification depends on correlation. In calm markets many risky assets look loosely related; in a panic they
tend to fall together as everyone sells at once. A portfolio built on calm-period correlations can be much riskier
than it looks. Two assets with 20% volatility each, held 50/50, have about 15.5% portfolio volatility at correlation
0.2, but about 19.5% at 0.9.

### Recovery maths

Losses and gains are not symmetric:

`Gain needed to recover = L / (1 - L)`

A 20% loss needs 25% to get back; a 33% loss needs 50%; a 50% loss needs 100%. This is why limits on how much you
can lose matter more than squeezing out extra return.

### Limits that bite before the damage

- **Drawdown limit**: the largest fall from peak you are willing to tolerate. If a stress scenario breaches it, the
  portfolio is too risky for its owner, whatever the expected return.
- **Risk budget**: decide how much of the total risk each part may contribute, rather than only how much money.
- **Concentration limit**: a cap on any one holding, sector or country. One stock at 15% that falls 60% costs 9% of
  the whole portfolio on its own.

Write the limits down in your investment policy statement while calm, then check every new position against them.

> Rule of thumb: if a realistic stress scenario would force you to sell at the bottom, cut the risk now, while it
> is cheap to do so.
""",
            "example": {"title": "Worked example: stress-testing a 60/30/10 portfolio", "body": """
A fictional portfolio of **1,000,000**: 600,000 in a stock index fund, 300,000 in 10-year government bonds,
100,000 in cash. Its owner's drawdown limit is **20%**.

**Scenario A, a 2008 replay** (Damodaran: stocks -36.55%, 10-year bonds +20.10%, T-bills +1.40%):

1. Stocks: 600,000 x -36.55% = **-219,300**.
2. Bonds: 300,000 x +20.10% = **+60,300**.
3. Cash: 100,000 x 1.40% = **+1,400**.
4. Total: -219,300 + 60,300 + 1,400 = **-157,600**, or **-15.8%**. Inside the 20% limit.
5. Gain needed to recover: 0.158 / (1 - 0.158) = **18.7%**.

**Scenario B, stocks and bonds fall together** (hypothetical: stocks -30%, bonds -10%, cash 0%):

1. Stocks: 600,000 x -30% = **-180,000**.
2. Bonds: 300,000 x -10% = **-30,000**.
3. Total: **-210,000**, or **-21%**. This breaches the 20% limit.
4. Gain needed to recover: 0.21 / 0.79 = **26.6%**.

The bonds that cushioned scenario A made things worse in scenario B. The test does not say what to do; it shows
the owner which risk the portfolio is really carrying.
"""},
            "example2": {"title": "Worked example: diversification when correlation jumps", "body": """
Two assets, each with **20%** volatility, held **50/50**.

`Variance = w1^2 x s1^2 + w2^2 x s2^2 + 2 x w1 x w2 x corr x s1 x s2`

- Correlation 0.2: 0.25 x 0.04 + 0.25 x 0.04 + 2 x 0.25 x 0.2 x 0.04 = 0.024. Volatility = square root = **15.5%**.
- Correlation 0.9: 0.01 + 0.01 + 2 x 0.25 x 0.9 x 0.04 = 0.038. Volatility = **19.5%**.

Most of the diversification benefit disappears when correlation rises, which is what tends to happen in a crisis.
"""},
            "terms": [
                ("Stress test", "Working out what a portfolio would lose in a specific bad scenario, historical or invented."),
                ("Historical scenario", "A stress test that replays the asset returns of a real past episode, such as 2008."),
                ("Recovery return", "The gain needed to get back to a previous peak after a loss L, equal to L / (1 - L)."),
                ("Risk budget", "A plan for how much of a portfolio's total risk each holding or strategy may contribute."),
                ("Concentration limit", "A cap on how much of a portfolio may sit in one holding, sector or country."),
                ("Drawdown limit", "The largest fall from peak an investor or fund decides in advance it will tolerate."),
            ],
            "cards": [
                ("What is the difference between a historical and a hypothetical stress test?", "A historical one replays the returns of a real episode such as 2008; a hypothetical one applies an invented but plausible shock that may not be in your data."),
                ("A portfolio falls 40%. What gain does it need to recover?", "0.40 / 0.60 = 66.7%."),
                ("Why can a portfolio be riskier in a crisis than its normal correlations suggest?", "In panics many risky assets fall together, so correlations rise and the diversification measured in calm periods shrinks."),
                ("Stocks 70% fall 30%, bonds 30% rise 5%. What is the portfolio return?", "0.70 x -30% + 0.30 x 5% = -21% + 1.5% = -19.5%."),
                ("One holding is 12% of a portfolio and falls 50%. How much does the whole portfolio lose from it?", "0.12 x 50% = 6% of the portfolio."),
                ("What is a risk budget?", "A plan for how much of the total portfolio risk each part may contribute, rather than only how much money it gets."),
                ("A stress scenario breaches your drawdown limit. What does that tell you?", "That the portfolio carries more risk than you decided you could tolerate, so the mix or position sizes need looking at, whatever the expected return."),
                ("Why test a scenario where stocks and bonds fall together?", "Because the usual cushion from bonds is not guaranteed; in an inflation shock both can fall, and a 2008-only test would miss it."),
                ("True or false: a portfolio that passed a 2008 replay is safe in any crisis.", "False. The next crisis will differ; bonds rose in 2008 but can fall with stocks in other shocks. Use hypothetical scenarios too."),
            ],
            "calc": "crash",
            "links": [("Damodaran: historical returns", "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html")],
        },
        {
            "id": "backtest-overfitting",
            "title": "Multiple testing and backtest overfitting",
            "level": "Pro",
            "minutes": 11,
            "summary": "Why the best of many backtests looks good by luck alone, how to count trials, hold data back, and discount a Sharpe ratio for the search.",
            "body": """
The backtesting lesson covered the classic biases. This lesson is about the quieter killer: **multiple testing**.
Try enough variations on the same data and one of them will look brilliant by chance. The more you search, the
better the best result looks, and the less it means.

### The best of many is not typical

If a strategy has no skill, its measured Sharpe ratio over T years is roughly noise with a standard error of about
1 / square root of T (annualised, a common approximation). Test N such strategies and keep the best: its Sharpe is
the maximum of N noisy draws, which grows with N. Bailey and Lopez de Prado showed that after enough variations,
a Sharpe of 1.0 or more is likely by chance alone. Their **deflated Sharpe ratio** corrects for this, using the
number of trials and the shape of the returns.

`Expected best Sharpe (no skill) = E[max of N standard normals] / square root of T`

### Count every trial

The correction only works if N is honest. Every parameter tweak, universe change, filter or rebalancing rule you
tried counts, including the ones you abandoned. Keep a log of every run. Teams that only record the winners cannot
correct for the search afterwards.

### Hold data back

Split history into three parts: **training** to fit the model, **validation** to choose between versions, and a
**hold-out set** that you look at once, at the end. Every time you peek at the hold-out and change something, it
becomes validation data. When labels overlap in time, use purged cross-validation with an embargo so information
does not leak between the folds.

### How long is long enough?

The idea behind **minimum backtest length**: the more trials you run, the more years you need before a given Sharpe
stands out from the luck of the search. Roughly, years needed = (expected best z-score / target Sharpe) squared.

### Haircuts and the probability of overfitting

A blunt fix is a **Sharpe haircut**: shrink a reported Sharpe, or demand a higher t-statistic, in proportion to how
many tests were run, as a Bonferroni-style correction does for p-values. Bailey, Borwein, Lopez de Prado and Zhu
(Journal of Computational Finance, 2017) estimate the **probability of backtest overfitting**: how often the
configuration that wins in-sample ends up below the median out of sample.

> Common mistake: reporting the winning variant's Sharpe without the number of variants tried. Without N, the
> Sharpe cannot be judged.
""",
            "example": {"title": "Worked example: 200 strategies with no skill", "body": """
A researcher tests **200** strategy variants on **5 years** of data. Suppose none has any real edge.

1. **Noise level**: the standard error of an annualised Sharpe over 5 years is about 1 / square root of 5 =
   1 / 2.236 = **0.447**.
2. **Best of 200 draws**: tables of normal order statistics put the expected maximum of 200 standard normals at
   about **2.75**. (The quick formula square root of (2 x ln N) = square root of (2 x 5.30) = 3.26 overstates it at
   this size; both are approximations.)
3. **Expected best Sharpe**: 2.75 x 0.447 = **1.23**.

So a reported Sharpe of about 1.2 is roughly what the luckiest of 200 skill-less strategies would show.

4. **How many years would make a Sharpe of 1.0 stand out?** Using the minimum backtest length idea:
   (2.75 / 1.0)^2 = **7.6 years**. With only 5 years, a best Sharpe near 1 tells you almost nothing.
5. **If only 10 variants had been tried**, the expected maximum of 10 standard normals is about 1.54, so the
   expected best Sharpe would be 1.54 x 0.447 = **0.69**. The same backtest result means more when the search was
   smaller.

This is simplified (it ignores fat tails and correlation between variants), but it shows why the count of trials
belongs next to every Sharpe ratio.
"""},
            "example2": {"title": "Worked example: a Bonferroni-style haircut", "body": """
A strategy shows a Sharpe of **1.5** over **6 years**.

1. t-statistic: 1.5 x square root of 6 = 1.5 x 2.449 = **3.67**.
2. Two-sided p-value for t = 3.67: about **0.00024**.
3. After **50** trials, Bonferroni multiplies by 50: 0.00024 x 50 = **0.012**. Still below 0.05.
4. After **1,000** trials: 0.00024 x 1,000 = **0.24**. No longer convincing.

Same backtest, very different verdict, depending only on how hard the researcher searched.
"""},
            "terms": [
                ("Multiple testing", "Running many tests on the same data, which makes it likely that some look significant by chance."),
                ("Hold-out set", "Data kept aside and used once, at the end, to check a finished model; peeking at it turns it into validation data."),
                ("Minimum backtest length", "The idea that the more trials you run, the more years of data you need before a given Sharpe ratio means anything."),
                ("Sharpe haircut", "Shrinking a reported Sharpe ratio, or demanding a higher t-statistic, to allow for how many strategies were tried."),
                ("Probability of backtest overfitting", "An estimate of how often the best in-sample configuration ends up below the median out of sample."),
            ],
            "cards": [
                ("Why does the best of many backtests look good even with no skill?", "Each backtest's Sharpe is partly noise. The maximum of many noisy draws grows with the number of draws, so the winner looks impressive by luck alone."),
                ("Roughly what is the standard error of an annualised Sharpe ratio over 9 years for a strategy with no skill?", "About 1 / square root of 9 = 0.33."),
                ("Expected max of 100 standard normals is about 2.5. Over 4 years, what Sharpe would the best of 100 skill-less strategies show?", "2.5 / square root of 4 = 2.5 / 2 = 1.25."),
                ("What counts as a trial when correcting for multiple testing?", "Every variant you ran: parameter tweaks, different universes, filters, rebalancing rules, including the ones you abandoned."),
                ("What are the three data splits, and what is each for?", "Training to fit, validation to choose between versions, and a hold-out set looked at once at the end to check the finished model."),
                ("Why do overlapping labels need purging and an embargo?", "When a label covers several days, training and test samples can share information; purging removes the overlap and the embargo adds a gap so nothing leaks."),
                ("A Sharpe of 1.2 has a two-sided p-value of 0.001. After 100 trials, what does a Bonferroni correction give?", "0.001 x 100 = 0.10, which no longer clears a 5% threshold."),
                ("What does the probability of backtest overfitting estimate?", "How often the configuration that wins in-sample ends up below the median out of sample; a high value means the selection process is picking noise."),
                ("True or false: a reported Sharpe ratio can be judged without knowing how many variants were tried.", "False. The number of trials decides how much of the Sharpe is the luck of the search."),
            ],
            "calc": "sharpe",
            "links": [("Bailey and Lopez de Prado: The Deflated Sharpe Ratio (SSRN)", "https://papers.ssrn.com/abstract=2460551"),
                      ("Bailey, Borwein, Lopez de Prado and Zhu: The Probability of Backtest Overfitting (SSRN)", "https://papers.ssrn.com/abstract=2326253")],
        },
        {
            "id": "capstone-case",
            "title": "Capstone: one company from filing to decision framework",
            "level": "Advanced",
            "minutes": 15,
            "summary": "Put the course together on one fictional company: statements, cash quality, ratios, multiples, a DCF, a reverse DCF, sizing and a pre-mortem.",
            "body": """
This capstone runs every earlier skill on one company, in the order a careful analyst would. The company,
Larchfield Instruments, is fictional and its numbers are made up for teaching. The goal is not a verdict to buy or
sell; it is a written framework that says what the numbers imply and what would change the view.

### Step 1: read the statements

Start with the 10-K or annual report: what the company sells, to whom, and how it makes money. Then the three
statements: revenue and margins from the income statement, debt and working capital from the balance sheet,
operating cash flow and capital spending from the cash flow statement.

### Step 2: check the quality of earnings

Compare cash with profit. **Cash conversion** is free cash flow divided by net income. Near or above 100% for
several years is reassuring; persistently low conversion asks for an explanation in the notes.

`Cash conversion = free cash flow / net income`

### Step 3: ratios and a multiples cross-check

Work out margins, return on invested capital and leverage, then compare P/E and EV/EBITDA with peers and with the
company's own history. Multiples give a market-based **cross-check**: a fast second opinion on the DCF.

### Step 4: the DCF and the reverse DCF

Build a **base case**: five years of free cash flow growth, a discount rate, a terminal growth rate. Then flip it:
what growth does today's price imply? A reverse DCF turns a price into a claim about the future that you can judge.
Run sensitivity: the discount rate and terminal assumptions usually move value more than anything else.

### Step 5: margin of safety and sizing

Compare the price with a range of values, not one number. Any position must also fit portfolio rules decided in
advance, such as a cap per holding.

### Step 6: the pre-mortem and the thesis

Write the **investment thesis** in three sentences, then imagine it failed and list why. Each reason becomes a
**thesis breaker**: a specific, checkable event (margins below a level, a key customer lost) that would change your
view. Put the dates you will check them in your calendar.

> Rule of thumb: if you cannot state what would prove you wrong, you have a hope, not a thesis.
""",
            "example": {"title": "Worked example: Larchfield Instruments (a fictional company)", "body": """
Figures in millions except per share. Price **30**, shares **50**, net debt **100**.

**Statements**: revenue 800, operating income 120, depreciation 25, net income 84, operating cash flow 110, capital
spending 30, invested capital 600, tax rate 25%.

1. **Quality**: free cash flow = 110 - 30 = **80**. Cash conversion = 80 / 84 = **95%**. Healthy.
2. **Ratios**: operating margin 120 / 800 = **15%**. After-tax operating profit 120 x 0.75 = 90; ROIC = 90 / 600 = **15%**.
3. **Multiples**: EPS = 84 / 50 = 1.68; P/E = 30 / 1.68 = **17.9**. Market cap 1,500; EV = 1,600; EBITDA = 145;
   EV/EBITDA = **11.0**.
4. **Base-case DCF** (assumptions: free cash flow grows 6% a year for five years, discount rate 9%, terminal growth
   2.5%; free cash flow used as a stand-in for cash flow to the firm, a simplification):
   - Cash flows: 84.8, 89.9, 95.3, 101.0, 107.1. Present values: 77.8, 75.7, 73.6, 71.6, 69.6; total **368.2**.
   - Terminal value: 107.1 x 1.025 / (0.09 - 0.025) = **1,688**; present value 1,688 / 1.09^5 = **1,097**.
   - Enterprise value 368.2 + 1,097 = 1,465. Equity = 1,465 - 100 = 1,365. Per share **27.3**.
5. **Sensitivity**: at an 8% discount rate, 32.7; at 10%, 23.3.
6. **Reverse DCF**: holding the other inputs, a price of 30 implies about **8.1%** a year growth for five years.
7. **Margin of safety**: the base case (27.3) is below the price (30), so there is none on these assumptions.
8. **Sizing rule**: a 5% cap in a 200,000 portfolio means at most 10,000, about 333 shares.

**Framework**: the price assumes about 8% growth against 6% in the base case. The view would change if growth runs
above 8% with a 15% margin intact, or if the price falls; it would worsen if margins slip toward 12% or cash
conversion falls below 80%. Note too that 75% of the value (1,097 of 1,465) sits in the terminal value.
"""},
            "example2": {"title": "Worked example: a pre-mortem for Larchfield", "body": """
It is two years later and the Larchfield thesis has failed. Possible reasons, each turned into a thesis breaker:

1. **Its largest customer moved to a rival.** Breaker: revenue from the top customer (in the segment note) falls by
   more than a quarter.
2. **Price competition squeezed margins.** Breaker: operating margin below 12% for two quarters in a row.
3. **Profits stopped turning into cash.** Breaker: cash conversion under 80% for a full year.

Each one is a number you can find in a filing, with a date to check it.
"""},
            "terms": [
                ("Cash conversion", "Free cash flow divided by net income; shows how much reported profit turns into cash."),
                ("Base case", "The central set of assumptions in a valuation, before testing better and worse cases."),
                ("Investment thesis", "A short written statement of why an investment could work and what has to happen for it to do so."),
                ("Thesis breaker", "A specific, checkable event that would show an investment thesis is wrong."),
                ("Valuation cross-check", "Using a second method, such as peer multiples, to test whether a DCF value is reasonable."),
            ],
            "cards": [
                ("Free cash flow is 45 and net income is 60. What is the cash conversion, and what does it suggest?", "45 / 60 = 75%. A quarter of profit is not turning into cash, so check working capital and capital spending in the notes."),
                ("In what order does the capstone work through a company?", "Statements, quality of earnings, ratios and multiples, DCF and reverse DCF, margin of safety and sizing, then the pre-mortem and thesis."),
                ("Price 40, EPS 2.50. What is the P/E?", "40 / 2.50 = 16."),
                ("A five-year DCF gives enterprise value 2,000 with net debt 300 and 50 million shares. What is the value per share?", "(2,000 - 300) / 50 = 34."),
                ("Why run a reverse DCF after the base case?", "It turns the current price into the growth the market is assuming, which you can judge against history and the business, instead of defending one point estimate."),
                ("What makes a good thesis breaker?", "A specific number you can check in a filing by a date, such as margin below 12% for two quarters, not a vague worry."),
                ("Why is a multiples cross-check useful next to a DCF?", "It is a fast, market-based second opinion; a DCF far from peers' multiples sends you back to test the assumptions."),
                ("Terminal value is 75% of enterprise value. What should you check?", "The terminal growth and discount rate assumptions, because small changes there move most of the value."),
                ("True or false: a capstone valuation should end with a clear buy or sell call.", "False. It should end with what the numbers imply, the range of values, and the specific events that would change the view."),
            ],
            "calc": "dcf",
            "links": [("SEC EDGAR full-text search", "https://www.sec.gov/edgar/search/")],
        },
    ],
}
