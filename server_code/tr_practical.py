"""Track: Investing in the real world. Content for Master Investor (see tools/CONTENT_BRIEF.md)."""

TRACK = {
    "id": "practical",
    "title": "Investing in the real world",
    "level": "Intermediate",
    "blurb": "The everyday building blocks: how ETFs really work, the accounts that shelter your returns, bond ladders "
             "and credit, real estate through REITs, the risks of crypto, and the behaviour that costs investors most.",
    "lessons": [
        {
            "id": "etfs-index-investing",
            "title": "ETFs and index investing in depth",
            "level": "Beginner",
            "minutes": 9,
            "summary": "How an ETF keeps its price close to what it holds, how to judge one by what it actually costs, and why indexing is hard to beat.",
            "body": """
An **exchange-traded fund (ETF)** is a fund whose shares trade on a stock exchange all day, like a company's
shares. Most ETFs track an index: they simply hold what the index holds, in the same proportions.

### How an ETF's price stays close to its holdings

Behind the scenes, large firms called **authorised participants** can create new ETF shares by handing the fund a
basket of the underlying securities, or redeem shares by handing them back for the basket. They deal in big blocks
called **creation units** (the SEC's investor bulletin gives 50,000 shares as an example). If the ETF's market price
drifts above the value of its holdings, they create shares and sell them; if it drifts below, they buy shares and
redeem them. That arbitrage pulls the price back towards the **net asset value (NAV)**. In calm, liquid markets the
gap is usually tiny; in stressed markets, or for ETFs holding hard-to-trade assets, it can widen.

### Judge the cost you actually get

The expense ratio is the advertised yearly fee, but what you experience is the **tracking difference**: the fund's
return minus its index's return over a period.

`Tracking difference = Fund return - Index return`

It includes the fee plus trading costs, cash drag and any income from lending securities. Also check the bid-ask
spread you pay to trade, especially for small or niche ETFs.

### Why indexing is hard to beat

Before costs, all investors together earn the market return, so the average active dollar must trail the average
passive dollar once its higher costs are paid. The evidence agrees: S&P's SPIVA scorecard for 2024 found that 65% of
actively managed US large-cap funds trailed the S&P 500 that year, close to the 64% average over the scorecard's 24
years. Picking the minority that will win in advance is the hard part.

### Index choices matter

Most popular indexes are cap-weighted, so the biggest companies dominate. Equal-weight, factor and thematic
indexes behave very differently. Read what the index holds, not just its name.

### Leveraged and inverse ETFs

These aim for a multiple of the index's return **for one day**. Held for longer, their returns can drift far from
that multiple; the SEC warns that investors can lose a lot of money even when the index ends up where it started.

> Common mistake: buying a thematic ETF because the theme sounds exciting. Check what it holds, its tracking
> difference and how its index picks companies.
""",
            "example": {"title": "Worked example: tracking difference versus the fee", "body": """
Meridian World Equity ETF (a fictional fund) charges an expense ratio of 0.20%. Last year:

1. Index return: **8.00%**. Fund return: **7.78%**.
2. Tracking difference: 7.78 - 8.00 = **-0.22 percentage points**.
3. The fee explains 0.20 of that. The other 0.02 is trading costs and cash drag, partly offset by income from
   lending shares.

A rival fund, Corbel Global Index ETF (also fictional), charges 0.12% but returned 7.70% on the same index:

4. Tracking difference: 7.70 - 8.00 = **-0.30 points**, worse than Meridian despite the lower fee.

Over 10 years on 50,000, at an 8% index return:

5. Meridian: 50,000 x 1.0778^10 = about **105,800**.
6. Corbel: 50,000 x 1.0770^10 = about **105,000**.

One year proves little, so compare tracking difference over several years before deciding which fee is real.
"""},
            "example2": {"title": "Worked example: a 2x daily ETF in a choppy market", "body": """
An index starts at 100. A fictional 2x daily leveraged ETF on it also starts at 100.

1. Day 1: index +10% to **110**. The 2x ETF gains 20% to **120**.
2. Day 2: index -10% to 110 x 0.90 = **99**. The 2x ETF loses 20%: 120 x 0.80 = **96**.
3. Over two days the index lost 1%. Twice that would be -2%, but the ETF lost **4%**.

Repeat that pattern for ten pairs of days:

4. Index: 0.99^10 = 0.904, a fall of about **9.6%**.
5. 2x ETF: 0.96^10 = 0.665, a fall of about **33.5%**, far more than twice the index's loss.

Daily resetting makes the long-run result depend on the path, not just where the index ends. That is why these
products are built for short holding periods.
"""},
            "terms": [
                ("Authorised participant", "A large financial firm allowed to create and redeem an ETF's shares directly with the fund, in exchange for baskets of the underlying securities."),
                ("Creation unit", "The large block of ETF shares (often tens of thousands) that authorised participants create or redeem at once."),
                ("Net asset value (NAV)", "The value of everything a fund holds, minus its liabilities, divided by the number of shares."),
                ("Tracking difference", "A fund's return minus its index's return over a period: the real all-in cost of owning an index fund."),
                ("Leveraged ETF", "An ETF that aims to deliver a multiple, such as 2x or -1x, of its index's return for a single day."),
            ],
            "cards": [
                ("What keeps an ETF's market price close to its net asset value?", "Arbitrage by authorised participants: when the price is above NAV they create shares and sell them, when it is below they buy shares and redeem them for the underlying basket, pushing the price back towards NAV."),
                ("What is tracking difference, and why is it more useful than the expense ratio?", "The fund's return minus its index's return. It captures the fee plus trading costs, cash drag and lending income, so it shows what owning the fund actually cost."),
                ("An index returns 6.0% and the ETF tracking it returns 5.85%. What is the tracking difference?", "5.85 - 6.0 = -0.15 percentage points: the fund trailed its index by 0.15 points that year."),
                ("Why must the average actively managed dollar trail the average passive dollar after costs?", "Before costs, all investors together hold the market and earn its return. Active management costs more, so after costs the average active dollar must earn less."),
                ("What did S&P's SPIVA scorecard find for US large-cap active funds in 2024?", "65% of actively managed US large-cap funds trailed the S&P 500 in 2024, close to the 64% average over the scorecard's 24-year history."),
                ("A 2x daily leveraged ETF: the index rises 10% then falls 10%. What happens to the index and the ETF?", "Index: 1.10 x 0.90 = 0.99, down 1%. ETF: 1.20 x 0.80 = 0.96, down 4%. Daily resetting makes the ETF lose more than twice the index in choppy markets."),
                ("When can an ETF's price move well away from its NAV?", "In stressed markets or when the ETF holds assets that are hard to trade, such as some bonds or small foreign stocks, because arbitrage becomes harder and more costly."),
                ("What should you check about an index before buying an ETF that tracks it?", "What it holds and how it picks and weights companies: cap-weighted, equal-weight, factor or thematic indexes behave very differently even with similar names."),
                ("True or false: a cheaper expense ratio always means a cheaper fund to own.", "False. Tracking difference can differ from the fee because of trading costs, cash drag and lending income, so a fund with a higher fee can still trail its index by less."),
            ],
            "calc": "compound",
            "links": [
                ("Investor.gov: mutual funds and ETFs", "https://www.investor.gov/introduction-investing/investing-basics/investment-products/mutual-funds-and-exchange-traded-2"),
                ("S&P Dow Jones Indices: SPIVA US year-end 2024", "https://www.spglobal.com/spdji/en/spiva/article/spiva-us-year-end-2024/"),
            ],
        },
        {
            "id": "accounts-and-wrappers",
            "title": "Investment accounts and tax wrappers",
            "level": "Beginner",
            "minutes": 9,
            "summary": "The two main kinds of tax-sheltered account, examples from the US, Canada and the UK, and the rules people trip over.",
            "body": """
The same investment can leave you with very different amounts depending on the **account** it sits in. Most
countries offer accounts that shelter investment returns from tax, usually with yearly limits and rules on
withdrawals. This lesson explains the common shapes. It is general education, not tax advice: rules change, and
your own situation matters.

### Two basic shapes

- **Tax-deferred**: contributions reduce your taxable income now; the money grows untaxed; withdrawals are taxed
  as income later. Examples: a traditional 401(k) or IRA in the US, an RRSP in Canada, a workplace or personal
  pension in the UK.
- **Tax-free**: you contribute money that has already been taxed; growth and qualifying withdrawals are tax-free.
  Examples: a Roth IRA or Roth 401(k) in the US, a TFSA in Canada, an ISA in the UK.

If your tax rate is the same when you put money in and when you take it out, the two shapes give the same result.
Deferred wins if your rate later is lower; tax-free wins if it is higher.

`Deferred after tax = Contribution x Growth x (1 - later tax rate)`

### Limits, as of November 2026

- **US (2026)**: 401(k) employee limit 24,500 dollars (plus 8,000 catch-up from age 50, or 11,250 at ages 60 to 63);
  IRA limit 7,500 dollars (plus 1,100 catch-up from 50). Roth IRA eligibility phases out at higher incomes.
- **Canada (checked December 2026)**: TFSA 7,000 dollars of new room for 2026 and 7,500 for 2027, with unused room
  carried forward; RRSP 18% of last year's earned income up to 33,810 dollars for 2026 and 35,390 for 2027; FHSA, for a
  first home, 8,000 dollars a year and 40,000 in a lifetime. [The three Canadian accounts side by side](#canada).
- **UK (2026/27 tax year, 6 April 2026 to 5 April 2027)**: 20,000 pounds across your ISAs. Changes to how much may
  go into cash ISAs from April 2027 have been announced and debated, so check GOV.UK for the current position.

Limits are usually updated every year: always check the official source.

### Rules people trip over

- **Over-contributing** can trigger penalty taxes (Canada charges 1% a month on excess TFSA amounts, and on RRSP excesses above a small buffer).
- **Early withdrawals** from retirement accounts can carry penalties or lose their tax advantage.
- **Employer matching**: many workplace plans add money when you contribute. Not contributing enough to get the
  full match leaves part of your pay unclaimed.
- **Order matters**: a common general sequence is emergency fund, then any employer match, then high-interest debt,
  then other sheltered accounts. Your own priorities may differ.

> Rule of thumb: the account is a container, not an investment. Decide what to hold separately from where to hold it.
""",
            "example": {"title": "Worked example: deferred versus tax-free, same money", "body": """
You have 10,000 of salary to invest for 25 years at 7% a year. Your tax rate today is 25%.

**Tax-deferred account** (the full 10,000 goes in, tax is paid on the way out):

1. Growth factor: 1.07^25 = **5.4274**.
2. Value after 25 years: 10,000 x 5.4274 = **54,274**.
3. If your tax rate at withdrawal is 25%: 54,274 x 0.75 = **40,706** after tax.

**Tax-free account** (tax is paid first, so 10,000 x 0.75 = 7,500 goes in):

4. Value after 25 years: 7,500 x 5.4274 = **40,706**, with no tax to pay.

Same tax rate, same result. Now change the later rate:

5. Later rate 15%: deferred gives 54,274 x 0.85 = **46,133**, beating tax-free.
6. Later rate 35%: deferred gives 54,274 x 0.65 = **35,278**, losing to tax-free.

The choice is really a bet on your future tax rate. Many people hold both kinds to spread that bet.
"""},
            "example2": {"title": "Worked example: an employer match", "body": """
A fictional plan matches 50% of what you contribute, on contributions up to 6% of salary. Your salary is 60,000.

1. Contribute 3% (1,800): the employer adds 50% = **900**. Total going in: 2,700.
2. Contribute 6% (3,600): the employer adds **1,800**. Total going in: 5,400.
3. Contribute 8% (4,800): the match is still capped at 1,800, because only the first 6% is matched.

Moving from 3% to 6% costs you 1,800 more and brings 900 more from the employer: an immediate 50% return on that
extra money before any investment growth. Above 6%, extra contributions still get the account's tax treatment but
no match. That is why "at least enough to get the full match" is common general guidance.
"""},
            "terms": [
                ("Tax-deferred account", "An account where contributions reduce taxable income now and withdrawals are taxed later, such as a traditional 401(k), an IRA or an RRSP."),
                ("Tax-free account", "An account funded with already-taxed money whose growth and qualifying withdrawals are not taxed, such as a Roth IRA, a TFSA or an ISA."),
                ("Contribution room", "How much you are allowed to put into a sheltered account in a period, set by law and sometimes carried forward if unused."),
                ("Employer match", "Money an employer adds to a workplace retirement plan in proportion to what the employee contributes, usually up to a cap."),
                ("Over-contribution", "Putting more into a sheltered account than the rules allow, which can trigger penalty taxes until the excess is removed."),
            ],
            "cards": [
                ("What is the difference between a tax-deferred and a tax-free account?", "Tax-deferred: contributions cut your taxable income now and withdrawals are taxed later. Tax-free: you contribute already-taxed money and qualifying withdrawals are not taxed."),
                ("If your tax rate is the same today and at withdrawal, which shape gives more money?", "Neither: they give the same result. 10,000 deferred at 25% tax and 7,500 tax-free both end at the same after-tax amount for the same growth."),
                ("When does a tax-deferred account beat a tax-free one?", "When your tax rate at withdrawal is lower than your tax rate when you contributed."),
                ("Give a tax-free account example from three countries.", "US: Roth IRA or Roth 401(k). Canada: TFSA. UK: ISA."),
                ("What were the 2026 US limits for a 401(k) and an IRA (before catch-up contributions)?", "24,500 dollars for a 401(k) employee contribution and 7,500 dollars for an IRA, as of November 2026."),
                ("How is a Canadian's 2026 RRSP limit set?", "18% of the previous year's earned income, up to a maximum of 33,810 dollars for 2026, plus any unused room carried forward."),
                ("A plan matches 50% of contributions up to 6% of a 50,000 salary. What is the largest match, and what must you contribute to get it?", "6% of 50,000 is 3,000; the match is 50% of that, 1,500. You must contribute at least 3,000 to get the full 1,500."),
                ("What can happen if you put more into a Canadian TFSA than your room allows?", "The excess is charged a penalty tax of 1% a month until it is removed (the RRSP has a similar monthly penalty above a small buffer)."),
                ("True or false: an ISA, TFSA or Roth IRA is an investment.", "False. They are accounts, containers with tax rules. What you hold inside them (funds, shares, cash) is the investment."),
            ],
            "calc": "compound",
            "links": [
                ("IRS: 2026 401(k) and IRA limits", "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500"),
                ("Canada Revenue Agency: TFSA contribution room", "https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account/contributing/calculate-room.html"),
                ("GOV.UK: Individual Savings Accounts", "https://www.gov.uk/individual-savings-accounts"),
            ],
        },
        {
            "id": "bond-portfolios",
            "title": "Bond ladders, bond funds and credit risk",
            "level": "Intermediate",
            "minutes": 10,
            "summary": "How to build a bond ladder, why a bond fund behaves differently from one bond, and how to judge whether a credit spread pays for the risk.",
            "body": """
The bonds lesson covered prices, yields and duration for one bond. Real portfolios hold many, and the way you hold
them changes how they behave.

### Duration in practice

FINRA's rule of thumb: for every 1 percentage point change in interest rates, a bond's price moves the opposite way
by roughly its duration in percent. A duration of 10 means about a 10% fall if rates rise by 1 point. Funds publish
their duration on their fact sheets. A useful link: if you hold a bond portfolio for about as long as its duration,
the higher income you reinvest after a rate rise roughly makes up for the price fall, so duration is also a guide to
the holding period over which rate moves roughly cancel out.

### The ladder

A **bond ladder** splits money across bonds maturing in different years, say one, two, three, four and five years.
Each year the shortest bond matures and the cash goes into a new five-year bond at the top. You get:

- regular cash coming back every year, which can fund spending;
- an average yield across the curve, without betting on where rates go;
- the option of holding every bond to maturity, so price swings in between matter less if the issuers pay.

### One bond versus a bond fund

An individual bond held to maturity returns its face value if the issuer pays. A bond fund never matures: it keeps
buying and selling to hold a steady duration. So a fund's price can stay down after rates rise, but its yield rises
too as it buys new bonds. Funds give wide diversification for small amounts; individual bonds give a known end date.

### Is the credit spread worth it?

A corporate bond pays a **credit spread** over a government bond partly because it might default. The average yearly
cost of defaults is the **expected credit loss**:

`Expected loss = Default probability x Loss given default`

Loss given default is the share you lose if the issuer fails, that is 1 minus the recovery rate. If the spread is
much bigger than the expected loss, investors are also being paid for liquidity and for the fact that defaults
cluster in recessions, exactly when the rest of a portfolio is falling.

### Other bond risks

**Call risk**: many bonds let the issuer repay early, usually when rates have fallen, so you get cash back just when
reinvesting pays less. **Inflation risk**: fixed coupons buy less over time.

> Common mistake: chasing the highest yield in a bond fund without checking its duration and credit quality. A high
> yield usually means more rate risk, more default risk, or both.
""",
            "example": {"title": "Worked example: a five-rung ladder", "body": """
You put 50,000 into five fictional government bonds, 10,000 each:

1. Maturities and yields: 1 year 3.8%, 2 years 3.9%, 3 years 4.0%, 4 years 4.1%, 5 years 4.2%.
2. Average yield: (3.8 + 3.9 + 4.0 + 4.1 + 4.2) / 5 = **4.0%**.
3. Yearly income, bonds bought at face value: about 380 + 390 + 400 + 410 + 420 = **2,000**.
4. After year one, the 1-year bond returns 10,000. You buy a new 5-year bond with it.

Two cases for that new bond:

5. Rates have risen and it yields 5.0%: income on that rung rises from 380 to **500**.
6. Rates have fallen and it yields 3.0%: income on that rung falls to **300**.

Either way only a fifth of the ladder is repriced each year, so income adjusts gradually. Meanwhile the four older
bonds can be held to maturity whatever their market prices do.
"""},
            "example2": {"title": "Worked example: does the spread pay for defaults?", "body": """
A fictional high-yield bond yields 7.5%. A government bond of the same maturity yields 4.0%.

1. Credit spread: 7.5 - 4.0 = **3.5 percentage points**.
2. Suppose the yearly default probability for bonds like this is 3% and investors usually recover 40% of face value
   after a default. Loss given default = 1 - 0.40 = **60%**.
3. Expected credit loss: 0.03 x 0.60 = **1.8% a year**.
4. Expected extra return over the government bond: 3.5 - 1.8 = about **1.7 points a year**.

Now a recession case: the default rate jumps to 8% and recovery falls to 30%.

5. Expected loss: 0.08 x 0.70 = **5.6%**, more than the whole 3.5-point spread.

The spread is decent compensation in normal years and a loss in bad ones, which tend to arrive when shares are also
falling.
"""},
            "terms": [
                ("Bond ladder", "A set of bonds with staggered maturities, where each maturing bond is reinvested at the long end to keep the ladder going."),
                ("Default probability", "The chance that a borrower fails to pay interest or principal on time over a period, often quoted per year."),
                ("Loss given default", "The share of a bond's value lost if the issuer defaults: 1 minus the recovery rate."),
                ("Expected credit loss", "The average loss from defaults per year: default probability times loss given default."),
                ("Call risk", "The risk that an issuer repays a callable bond early, usually after rates fall, forcing you to reinvest at lower yields."),
            ],
            "cards": [
                ("A bond fund has a duration of 7. Rates rise by 1 percentage point. Roughly what happens to its price?", "It falls by about 7%, using FINRA's rule of thumb that price moves opposite to rates by roughly the duration in percent."),
                ("How does a bond ladder work?", "Money is split across bonds maturing in different years. Each year the shortest bond matures and the cash buys a new bond at the longest rung, so the ladder rolls forward."),
                ("Name two benefits of a bond ladder.", "Regular cash returns every year, an average yield across maturities without guessing where rates go, and the ability to hold each bond to maturity so price swings matter less."),
                ("Why does a bond fund behave differently from a single bond held to maturity?", "A fund never matures: it keeps trading to hold a steady duration, so it has no fixed date when you get face value back. After rates rise its price can stay lower, though its yield rises."),
                ("Default probability 2% a year, recovery 40%. What is the expected credit loss?", "Loss given default is 60%, so expected loss is 0.02 x 0.60 = 1.2% a year."),
                ("A corporate bond's spread is 2.0 points and its expected credit loss is 0.8% a year. What is the rest of the spread paying for?", "The other 1.2 points pays for liquidity and for the risk that defaults bunch up in recessions, when other investments are also falling."),
                ("What is call risk?", "The risk the issuer repays a callable bond early, typically after rates fall, so you get your money back just when reinvesting pays less."),
                ("Ladder income: a maturing 10,000 rung at 3.8% is reinvested at 5.0%. How does yearly income on that rung change?", "From 380 to 500 a year, an increase of 120."),
                ("True or false: a bond fund with a high yield is simply a better fund.", "False. A higher yield usually means longer duration, lower credit quality or both, so it comes with more risk of losses."),
            ],
            "calc": "bond",
            "links": [
                ("FINRA: interest rate changes and duration", "https://www.finra.org/investors/insights/bonds-interest-rate-changes-duration"),
            ],
        },
        {
            "id": "reits-real-estate",
            "title": "Real estate and REITs",
            "level": "Intermediate",
            "minutes": 9,
            "summary": "How listed property companies work, how to value them with net operating income and cap rates, and why leverage and rates move them so much.",
            "body": """
Owning buildings directly takes a lot of money, time and concentration in one place. A **real estate investment
trust (REIT)** lets you own a slice of many properties through a share that trades like any other.

### What makes a REIT a REIT

In the US, a company qualifies as a REIT if, among other tests, at least 75% of its assets are real estate (with cash
and government securities) and at least 75% of its gross income comes from real estate sources such as rents. In
return for paying out **at least 90% of its taxable income** to shareholders each year, it does not pay corporate tax
on the income it distributes. Many other countries have similar regimes, each with its own rules. The result is high
payouts and little retained cash, so REITs often raise new shares or debt to grow.

### Valuing property: NOI and cap rates

**Net operating income (NOI)** is a property's rent and other income minus its operating costs, before interest,
tax and depreciation. Property buyers compare NOI with price:

`Cap rate = NOI / Property value`

So a building earning 5 million of NOI, valued at a 5% cap rate, is worth 100 million. When interest rates rise,
buyers usually demand higher cap rates, and the same NOI is worth less.

### Earnings that make sense for property

Accounting depreciation is large for buildings and often does not match their real economic decline, so REITs report
funds from operations (FFO) and adjusted FFO (AFFO, after the spending needed to maintain buildings). Compare the
dividend with AFFO per share to see whether it is covered.

### Leverage amplifies everything

Most REITs borrow. The **loan-to-value ratio (LTV)** is debt divided by property value. Because the debt stays fixed
while property values move, a small change in cap rates becomes a big change in what is left for shareholders, the
**net asset value (NAV)** of the REIT. Listed REITs often trade at a premium or discount to that NAV.

### What to check

- **Occupancy** and lease length: how full the buildings are and how long tenants are committed.
- **Sector**: offices, warehouses, flats, shops, data centres and healthcare behave very differently.
- **Debt**: LTV, interest cover, and when the debt must be refinanced.
- **Tax**: REIT distributions are often taxed differently from ordinary company dividends; check local rules.

> Common mistake: buying a REIT for its high dividend yield without checking AFFO cover, LTV and the debt maturity
> schedule. A yield that looks too good often comes before a dividend cut.
""",
            "example": {"title": "Worked example: a REIT's NAV and a cap-rate shock", "body": """
Brookvale Logistics REIT (fictional) owns warehouses with NOI of **60 million** a year. Similar buildings sell at a
**5% cap rate**. It has **450 million** of debt and **50 million** shares, trading at 12.60.

1. Property value: 60 / 0.05 = **1,200 million**.
2. NAV: 1,200 - 450 = **750 million**, or 750 / 50 = **15.00 per share**.
3. Loan-to-value: 450 / 1,200 = **37.5%**.
4. Discount to NAV: (12.60 - 15.00) / 15.00 = **-16%**.

Now cap rates rise to 6% because interest rates went up:

5. Property value: 60 / 0.06 = **1,000 million**, down 16.7%.
6. NAV: 1,000 - 450 = **550 million**, or **11.00 per share**, down 26.7%.
7. LTV: 450 / 1,000 = **45%**.

The buildings lost a sixth of their value, but leverage made shareholders lose more than a quarter. That is also
why the market price may already be below the reported NAV.
"""},
            "example2": {"title": "Worked example: is the dividend covered?", "body": """
Brookvale (fictional) reports for the year:

1. FFO per share: **1.45**. Maintenance spending on roofs, docks and fit-outs: **0.25** per share.
2. AFFO per share: 1.45 - 0.25 = **1.20**.
3. Dividend per share: **1.02**.
4. Payout of AFFO: 1.02 / 1.20 = **85%**, so the dividend is covered with 0.18 per share to spare.
5. At a price of 12.60, dividend yield: 1.02 / 12.60 = **8.1%**; AFFO yield: 1.20 / 12.60 = **9.5%**.

Now suppose a big tenant leaves and AFFO falls to 0.95. Payout becomes 1.02 / 0.95 = **107%**: the REIT is paying
out more than it earns, and must borrow, sell buildings or cut the dividend.
"""},
            "terms": [
                ("Net operating income (NOI)", "A property's rental and other income minus its operating costs, before interest, tax and depreciation."),
                ("Cap rate", "Net operating income divided by property value: the yield a buyer gets before financing; higher cap rates mean lower values for the same income."),
                ("Loan-to-value ratio (LTV)", "Debt divided by the value of the property behind it; higher LTV means more leverage and more risk."),
                ("Net asset value per share (REIT)", "A REIT's property value minus its debt and other liabilities, divided by the number of shares."),
                ("Occupancy rate", "The share of a property's lettable space that is rented out."),
            ],
            "cards": [
                ("What must a US REIT pay out to keep its tax status?", "At least 90% of its taxable income each year, in return for not paying corporate tax on the income it distributes."),
                ("What is a cap rate, and what happens to property values when cap rates rise?", "NOI divided by property value. When cap rates rise, the same NOI is worth less, so values fall."),
                ("A building has NOI of 4 million and similar buildings trade at a 5% cap rate. What is it worth?", "4 / 0.05 = 80 million."),
                ("Why do REITs report FFO and AFFO instead of relying on net income?", "Depreciation on buildings is large and often does not reflect their real economic decline. FFO adds it back; AFFO also subtracts the spending needed to maintain the properties."),
                ("Property worth 500 million, debt 250 million. Values fall 10%. What happens to the equity?", "Property falls to 450 million and equity from 250 to 200 million, a 20% fall: leverage doubled the loss."),
                ("AFFO per share is 1.60 and the dividend is 1.80. What does that suggest?", "The dividend is not covered (payout 112.5%), so the REIT is funding part of it with debt, asset sales or new shares, and a cut becomes more likely."),
                ("Name three things to check before buying a REIT.", "Any three of: AFFO cover of the dividend, loan-to-value, debt maturities and interest cover, occupancy and lease length, and which property sector it is in."),
                ("Why are REITs sensitive to interest rates?", "Higher rates push up cap rates (lowering property values), raise borrowing costs on their debt, and make their dividends less attractive next to bond yields."),
                ("True or false: a REIT's high dividend yield means it is a safe income investment.", "False. A very high yield can signal an uncovered dividend, high leverage or falling property values, any of which can lead to a cut."),
            ],
            "calc": None,
            "links": [
                ("Investor.gov: publicly traded REITs", "https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-publicly-traded-reits"),
            ],
        },
        {
            "id": "crypto-risks",
            "title": "Crypto assets: how they work and the risks",
            "level": "Intermediate",
            "minutes": 9,
            "summary": "What a crypto asset is, who holds your keys, why there is no cash flow to value, and the platform and scam risks regulators keep warning about.",
            "body": """
A **crypto asset** is a digital token recorded on a blockchain, a shared ledger kept by many computers. Owning one
means controlling the **private key** that can move it. This lesson is about understanding the risks, not about
whether to own any.

### Keys and custody

Whoever holds the private key controls the coins. You can keep it yourself (**self-custody**), usually in a wallet
protected by a **seed phrase**, a list of words that can rebuild the key. Lose the phrase and the coins are gone;
reveal it and anyone can take them. Or you can leave coins with an exchange, which means trusting that firm.
Transactions on a blockchain generally cannot be reversed.

### Nothing to discount

Shares pay a claim on company profits; bonds pay coupons. Many crypto assets, bitcoin included, pay no cash flow, so
the valuation tools in this course do not apply. Their price depends on what the next buyer will pay, which is why
swings of more than half are common and drawdowns can last years.

### Platform risk

The SEC's investor alerts point out that crypto platforms often combine roles that are kept separate in regulated
markets: exchange, broker and custodian. That mix creates conflicts of interest. The SEC also warns that
**proof of reserves** reports are not audited financial statements and should be treated with great caution.
When a platform fails, customers may become unsecured creditors and wait years to recover part of their money.

### Stablecoins and "yield"

A **stablecoin** tries to hold a fixed value, usually one dollar, backed by reserves or by an algorithm. It is only
as stable as its reserves and the firm managing them. Offers of high yields on crypto deposits pay that money from
somewhere: lending to traders, other risky strategies, or new deposits. Ask where the yield comes from.

### Scams

Regulators warn of fake trading sites, sometimes built with AI tools, of "friends" met online who turn into
investment advisers, and of the difficulty of recovering money sent abroad. Check registration on official sites
before sending anything. Rules differ by country and are changing quickly, as of November 2026.

### Sizing

Because total loss is possible, many people treat any crypto holding as money they could lose completely and size
it accordingly.

`Portfolio hit = Position weight x Loss on the position`

> Rule of thumb: if someone guarantees returns, pressures you to act fast, or asks you to move money to a platform
> they recommend, stop and verify. Those are the patterns behind most crypto fraud.
""",
            "example": {"title": "Worked example: sizing a position that could fall 80%", "body": """
A portfolio is worth 50,000. The owner caps any speculative holding at 5%.

1. Maximum position: 50,000 x 0.05 = **2,500**, put into Halcyon, a fictional token.
2. Halcyon falls 80%. Loss: 2,500 x 0.80 = **2,000**.
3. Portfolio hit: 2,000 / 50,000 = **4%**. Painful, not ruinous.
4. To get back to 2,500, the token must rise from 500: 2,500 / 500 - 1 = **+400%**.

Now the same 80% fall with 40% of the portfolio in Halcyon (20,000):

5. Loss: 20,000 x 0.80 = **16,000**, a portfolio hit of **32%**.
6. The rest of the portfolio would need a gain of 16,000 / 34,000 = about **47%** just to get back to 50,000.

The size of the position, not the token, decides whether a crash is a setback or a disaster.
"""},
            "example2": {"title": "Worked example: a 20% yield offer", "body": """
A fictional platform offers 20% a year on stablecoin deposits. A government bill pays 4%.

1. The extra 16 points must come from somewhere: lending to traders, risky strategies or new deposits.
2. Suppose there is a 10% chance in a year that the platform fails and you recover nothing.
3. Expected value of 10,000 after a year: 0.90 x 12,000 + 0.10 x 0 = **10,800**, an expected return of **8%**.
4. With a 15% chance of failure: 0.85 x 12,000 = **10,200**, an expected **2%**, below the 4% bill.
5. Even in the 10% case, one outcome in ten is losing all 10,000.

Expected return falls quickly as the failure risk rises, and you rarely know that risk. The bill's 4% comes with
almost none of it.
"""},
            "terms": [
                ("Private key", "The secret number that controls a crypto address: whoever has it can move the coins."),
                ("Seed phrase", "A list of words that can rebuild a wallet's private keys; losing it can mean losing the coins, and revealing it lets anyone take them."),
                ("Self-custody", "Holding your own crypto keys instead of leaving the assets with an exchange or other firm."),
                ("Stablecoin", "A crypto token designed to hold a fixed value, usually one dollar, through reserves or an algorithm."),
                ("Proof of reserves", "A report by a crypto firm claiming to show the assets it holds; regulators warn it is not the same as audited financial statements."),
            ],
            "cards": [
                ("What does owning a crypto asset actually mean?", "Controlling the private key that can move it on the blockchain. Whoever has the key controls the coins."),
                ("What is the risk of self-custody, and what is the risk of leaving coins on an exchange?", "Self-custody: lose the seed phrase or reveal it and the coins are gone. Exchange: you rely on that firm staying solvent and honest."),
                ("Why don't DCF and multiples work for bitcoin?", "It pays no cash flow and has no earnings, so there is nothing to discount; its price depends on what other buyers will pay."),
                ("What conflict of interest does the SEC highlight at many crypto platforms?", "They often combine exchange, broker and custodian roles, which regulated markets keep separate, creating conflicts and risks for customers."),
                ("Why should proof of reserves be treated with caution?", "It is not an audited financial statement, and the SEC warns it can be used to obscure how safe customer assets really are."),
                ("A 5% position falls 80%. How much does the whole portfolio lose?", "0.05 x 0.80 = 4% of the portfolio."),
                ("A token falls 80%. What gain does it need to get back to where it started?", "From 20 to 100 is a rise of 80 / 20 = 400%."),
                ("A platform offers 20% a year on stablecoins. What question should you ask first?", "Where does the yield come from? Lending to traders, risky strategies or new deposits all carry risks that the headline rate hides."),
                ("True or false: a crypto transaction sent by mistake can usually be reversed by your bank.", "False. Blockchain transactions generally cannot be reversed, and money sent to fraudsters, especially abroad, is often very hard to recover."),
            ],
            "calc": "position",
            "links": [
                ("Investor.gov: crypto asset securities alert", "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/crypto-asset-securities"),
                ("FINRA: crypto asset risks", "https://www.finra.org/investors/investing/investment-products/crypto-assets/risks"),
            ],
        },
        {
            "id": "behavioural-finance",
            "title": "Behavioural finance: prospect theory and the behaviour gap",
            "level": "Intermediate",
            "minutes": 10,
            "summary": "Why losses loom larger than gains, how mental accounts and frequent checking distort choices, and what the research says trading too much costs.",
            "body": """
The behaviour lesson named the common biases. This one looks at the theory behind them and at what the evidence
says they cost.

### Prospect theory

Daniel Kahneman and Amos Tversky's **prospect theory** (1979, extended in 1992) describes how people actually
choose under risk:

- We judge outcomes as gains or losses from a **reference point**, often the price we paid, not by total wealth.
- Losses hurt more than equal gains please. In their 1992 study the median estimate was that losses weighed about
  2.25 times as much as gains. That came from a small group of students, and later studies find a wide range, but
  "roughly twice" is a common summary.
- We tend to play safe with gains and gamble to avoid locking in losses.

That explains the disposition effect: selling winners to lock in the good feeling and holding losers hoping to get
back to even.

### Mental accounting and narrow framing

**Mental accounting** is treating money differently depending on which mental "pot" it sits in: taking big risks
with a bonus or with gains ("house money") that you would never take with savings. **Narrow framing** is judging
each investment or each month alone instead of the whole portfolio over your horizon. Someone who checks prices
daily sees losses far more often than someone who checks yearly, and with loss aversion that pushes them towards
safer, lower-return choices.

### What overtrading costs

Brad Barber and Terrance Odean studied 66,465 US households at a discount broker from 1991 to 1996 (Journal of
Finance, 2000). The average household turned over 75% of its portfolio a year and earned 16.4% a year; the most
active traders earned 11.4%, while the market returned 17.9%. They pointed to **overconfidence**. The data are old
and come from one broker, and later researchers debate how large the harm is, but the costs of frequent trading are
well established.

### The behaviour gap, and why the number is disputed

The **behaviour gap** is the difference between what a fund earned and what the money in it earned, because people add
and withdraw at the wrong moments. Morningstar's "Mind the Gap" reports put it at about 1.2% a year for US funds.
Fulkerson, Jordan and Riley, university researchers, argue that most of that comes from how the gap is calculated and
that poor timing itself costs about 0.10% a year. So the size is open. What is not open is the arithmetic for one
person: selling after a fall and coming back later can cost a great deal. [Ten years, one decision a year](#sim) shows
the bill for your own clicks.

### Building a process around it

- Decide rules for buying, selling and rebalancing in advance, and write them down.
- Look at the whole portfolio, not single positions, and check less often.
- Keep a decision journal and review whether your reasoning held up.
- Automate contributions so the decision is made once.

`Cost of trading per year = Turnover x Cost per round trip`

> Rule of thumb: before a trade, ask whether you would make it if you had never owned the position and the
> price you paid had never existed.
""",
            "example": {"title": "Worked example: a fair bet that feels bad", "body": """
You are offered a coin flip: heads you win 150, tails you lose 100.

1. Expected value: 0.5 x 150 + 0.5 x (-100) = **+25**. On average the bet makes money.
2. Now weight losses 2.25 times as heavily, as in Tversky and Kahneman's 1992 median estimate.
3. Felt value: 0.5 x 150 + 0.5 x (-100 x 2.25) = 75 - 112.5 = **-37.5**.
4. The bet feels like a loser, so most people turn it down.

How big must the win be before it feels even?

5. Set 0.5 x W = 0.5 x 225, so W = **225**: the win must be 2.25 times the loss.

Now frame it as 100 such bets taken together:

6. Expected total: 100 x 25 = **+2,500**, and the chance of losing money overall is small.

Seen one at a time, each bet feels bad; seen as a portfolio, it is clearly attractive. That is narrow framing in
action.
"""},
            "example2": {"title": "Worked example: the cost of turnover", "body": """
Two investors start with 100,000 and earn the same 7% a year before trading costs.

1. The first trades rarely: costs are close to zero, so the net return stays **7%**.
2. The second turns over 200% of the portfolio a year at a cost of 0.5% per round trip (commissions, spreads and
   price impact). Cost per year: 2.00 x 0.5% = **1%**, so the net return is **6%**.
3. After 20 years: 100,000 x 1.07^20 = about **386,970**.
4. After 20 years: 100,000 x 1.06^20 = about **320,710**.
5. Gap: about **66,260**, roughly a sixth of the low-cost result, before counting any tax on realised gains.

Trading only pays if the decisions add more than the costs they create, every year.
"""},
            "terms": [
                ("Prospect theory", "Kahneman and Tversky's description of choice under risk: people judge gains and losses from a reference point and weigh losses more heavily than gains."),
                ("Reference point", "The level against which a person judges an outcome as a gain or a loss, often the price paid."),
                ("Mental accounting", "Treating money differently depending on its source or label, such as taking more risk with a bonus or past gains."),
                ("Narrow framing", "Judging each decision or short period on its own instead of as part of the whole portfolio over the full horizon."),
                ("Overconfidence", "Overestimating your own knowledge or skill; in investors it shows up as trading too much and diversifying too little."),
            ],
            "cards": [
                ("What are the two key claims of prospect theory?", "People judge outcomes as gains or losses from a reference point rather than by total wealth, and losses weigh more heavily than equal gains."),
                ("How strong did Tversky and Kahneman's 1992 study estimate loss aversion to be, and what is the caveat?", "A median of about 2.25: losses weighed roughly twice as much as gains. It came from a small group of students, and later studies find a wide range."),
                ("A bet wins 150 or loses 100 on a coin flip. What is its expected value, and why do people refuse it?", "Expected value is +25. Weighting the loss about 2.25 times makes it feel like -37.5, so loss aversion makes a good bet feel bad."),
                ("What is mental accounting? Give an investing example.", "Treating money differently by its label or source, such as gambling with gains as house money while being cautious with savings, even though all of it is equally your money."),
                ("Why can checking your portfolio every day lead to worse long-run choices?", "Daily checks show losses far more often. With loss aversion, that steady pain pushes people towards safer, lower-return choices or panic selling: narrow framing."),
                ("What did Barber and Odean find about the most active traders in their 1991 to 1996 sample?", "The most active households earned 11.4% a year against 17.9% for the market, while the average household earned 16.4%. They attributed it to overconfidence."),
                ("Turnover 150% a year at 0.4% per round trip. What does trading cost per year?", "1.5 x 0.4% = 0.6% of the portfolio a year."),
                ("Name two process fixes for behavioural biases.", "Any two of: written rules decided in advance, judging the whole portfolio and checking less often, a decision journal, and automated contributions and rebalancing."),
                ("True or false: the disposition effect means investors hold winners too long.", "False. It means selling winners too early and holding losers too long, partly to avoid admitting a loss."),
            ],
            "calc": "compound",
            "links": [
                ("Barber and Odean: The Common Stock Investment Performance of Individual Investors", "https://faculty.haas.berkeley.edu/odean/papers/returns/returns.html"),
            ],
        },
    ],
}
