"""One chart a week: real yearly data, one question, the answer with its arithmetic, the source. The calendar picks the
chart (Reveal.week_no), so everybody has the same one; after the last it starts again, and the page says so.
`before` is the chart people see first. It must not give the answer away; `after` may."""
from . import history_math as H
from . import market_data as M

DAM = {"label": M.SOURCE, "url": M.SOURCE_URL}
NOTE = "US data, calendar years, dividends in, fees and taxes left out."


def _spec(label, series, y="num", **kw):
    return dict({"label": label, "x_fmt": "num", "y_fmt": y, "series": series}, **kw)


def _s(points, tone="brand", kind="line", name="", dash=False):
    return {"points": points, "tone": tone, "kind": kind, "name": name, "dash": dash}


def _bars(series, first=M.FIRST, last=M.LAST, tone="brand"):
    return _s([[y, round(series[y], 2)] for y in range(first, last + 1)], tone, "bars")


def _items():
    n = len(H.YEARS)
    ten = list(H.windows(10))
    avg = sum(H.S.values()) / n
    comp = H.per_year(H.growth(H.S, M.FIRST, n), n)
    bill_real = 100 * H.growth(H.BILL, M.FIRST, n, H.INFL)
    down = [y for y in H.YEARS if H.S[y] < 0]
    normal = [y for y in H.YEARS if 8 <= H.S[y] <= 12]
    lost10 = [a for a in ten if H.growth(H.S, a, 10) < 1]
    tw = list(H.windows(20))
    lost20 = [a for a in tw if H.growth(H.S, a, 20, H.INFL) < 1]
    best10 = max(H.per_year(H.growth(H.S, a, 10), 10) for a in ten)
    worst10 = min(H.per_year(H.growth(H.S, a, 10), 10) for a in ten)
    cash = [y for y in H.YEARS if H.BILL[y] < H.INFL[y]]
    gold = 100 * H.growth(H.GOLD, 1981, 20, H.INFL)
    home = H.per_year(H.growth(H.HOME, M.FIRST, n, H.INFL), n)
    fee = 100 * (1 - 0.99 ** 30)
    m60 = H.mix(60)
    f60, f100 = H.worst_fall(m60), H.worst_fall(H.S)
    sev = 100 * (H.growth(H.S, 1969, 10, H.INFL) - 1)
    back_n = H.years_back(H.S, 1929)
    back_r = H.years_back(H.S, 1929, H.INFL)
    hot = [y for y in H.YEARS if H.INFL[y] > 5]
    hot_bad = [y for y in hot if H.S[y] < H.INFL[y]]
    lost_dec = 100 * (H.growth(H.S, 2000, 10) - 1)
    bond_dec = 100 * (H.growth(H.BOND, 2000, 10) - 1)
    lead = [y for y in H.YEARS if H.BOND[y] > H.S[y]]
    save = 0.0
    for y in range(M.LAST - 29, M.LAST + 1):
        save = (save + 1000) * (1 + H.S[y] / 100.0)
    big_up = [y for y in H.YEARS if H.S[y] > 20]
    corp08, bond08 = H.CORP[2008], H.BOND[2008]
    steady = [[M.FIRST - 1, 100.0]]
    for y in H.YEARS:
        steady.append([y, steady[-1][1] * (1 + avg / 100)])

    return [
        {"id": "normal-year", "q": "Stocks returned %.1f%% in an average year. In how many of these %d years was the return anywhere near that, between 8%% and 12%%?" % (avg, n),
         "options": [str(len(normal)), "21", "38"], "right": 0,
         "before": _spec("Stock returns by year", [_bars(H.S)], "pct", zero=True), "before_title": "US stocks, return by year, %d to %d" % (M.FIRST, M.LAST),
         "answer": "%d years: %s." % (len(normal), ", ".join(map(str, normal))),
         "why": "An average year almost never happens. A plan that expects about 10% every year is surprised nearly every year."},
        {"id": "cash-century", "q": "100 dollars went into 3-month Treasury bills at the start of 1928 and the interest was always added. How much could it buy at the end of %d, in 1928 dollars?" % M.LAST,
         "options": ["About 14 dollars' worth", "About %d dollars' worth" % round(bill_real, 0), "About 2,600 dollars' worth"], "right": 1,
         "before": _spec("100 dollars in Treasury bills", [_s(H.line(H.BILL, M.FIRST, M.LAST), "brand", "area")]), "before_title": "100 dollars in Treasury bills, not adjusted for prices",
         "after": _spec("100 dollars in Treasury bills after inflation", [_s(H.line(H.BILL, M.FIRST, M.LAST, 100.0, H.INFL), "brand", "area")]), "after_title": "The same 100 dollars after inflation",
         "answer": "%d dollars grew to %s, and prices rose %.1f times: %s / %.1f = about %d." % (100, "{:,.0f}".format(100 * H.growth(H.BILL, M.FIRST, n)), H.growth(H.INFL, M.FIRST, n), "{:,.0f}".format(100 * H.growth(H.BILL, M.FIRST, n)), H.growth(H.INFL, M.FIRST, n), round(bill_real)),
         "why": "A rising line in money can be nearly flat in what it buys. Ask of every long chart: before or after inflation?"},
        {"id": "average-trap", "q": "The average yearly return was %.1f%%. If you really earned that every single year, would you have ended with more or less than investors in fact did?" % avg,
         "options": ["The same", "Less", "Much more"], "right": 2,
         "before": _spec("Stock returns by year", [_bars(H.S)], "pct", zero=True), "before_title": "US stocks, return by year",
         "after": _spec("Average against what happened", [_s(steady, "muted", "line", "%.1f%% every year" % avg, True), _s(H.line(H.S, M.FIRST, M.LAST), "brand", "line", "What happened")], log=True), "after_title": "100 dollars from 1928, each gridline ten times the last",
         "answer": "Much more: the average gives %s, reality gave %s. The growth that did happen equals %.1f%% a year." % ("{:,.0f}".format(steady[-1][1]), "{:,.0f}".format(100 * H.growth(H.S, M.FIRST, n)), comp),
         "why": "Falls hurt more than equal rises help: down 50% then up 50% leaves 75. Compare compound returns, never plain averages."},
        {"id": "ten-year-range", "q": "Pick any ten years in a row. The best stretch returned %.1f%% a year. What did the worst one return a year?" % best10,
         "options": ["%.1f%%" % worst10, "%.1f%%" % (worst10 * 5), "+3.0%"], "right": 0,
         "before": _spec("100 dollars in stocks", [_s(H.line(H.S, M.FIRST, M.LAST), "brand", "line")], log=True), "before_title": "100 dollars in stocks, each gridline ten times the last",
         "after": _spec("Return per year over ten years", [_s([[a, round(H.per_year(H.growth(H.S, a, 10), 10), 2)] for a in ten], "brand", "bars")], "pct", zero=True), "after_title": "Return per year over ten years, by first year",
         "answer": "%.1f%% a year. Stocks lost money in %d of %d ten-year stretches, all of them starting around 1929 or 1999." % (worst10, len(lost10), len(ten)),
         "why": "Ten years narrows the range a lot. It does not remove it."},
        {"id": "twenty-years", "q": "In how many of the %d twenty-year stretches since 1928 did US stocks lose buying power, dividends included?" % len(tw),
         "options": ["9", "%d" % len(lost20), "17"], "right": 1,
         "before": _spec("Stocks after inflation", [_s(H.line(H.S, M.FIRST, M.LAST, 100.0, H.INFL), "brand", "line")], log=True), "before_title": "100 dollars in stocks after inflation, each gridline ten times the last",
         "after": _spec("Real return per year over 20 years", [_s([[a, round(H.per_year(H.growth(H.S, a, 20, H.INFL), 20), 2)] for a in tw], "brand", "bars")], "pct", zero=True), "after_title": "Return per year after inflation over twenty years, by first year",
         "answer": "None. The weakest came out at %.1f%% a year after inflation." % min(H.per_year(H.growth(H.S, a, 20, H.INFL), 20) for a in tw),
         "why": "Read this one with care. It is one country that did well, and other markets have had losing stretches of twenty years and more. The record is a fact, not a promise."},
        {"id": "crash-math", "q": "A share falls by half. How much must it rise from there to be back where it was?",
         "options": ["50%", "75%", "100%"], "right": 2,
         "before": _spec("A fall by half", [_s([[0, 100], [1, 50]], "bad", "line")], zero=True), "before_title": "100 becomes 50",
         "after": _spec("Gain needed after a fall", [_s([[d, round(100 * (1 / (1 - d / 100.0) - 1), 1)] for d in (10, 20, 30, 40, 50, 60, 70)], "brand", "bars")], "pct", zero=True), "after_title": "Gain needed to get back, by size of the fall (%)",
         "answer": "100%: 50 has to double. The rule is 1 / (1 - fall) - 1, so a fall of 20% needs 25%, and a fall of 70% needs 233%.",
         "why": "This is arithmetic, not history, and it explains why deep falls take so long to repair."},
        {"id": "fee-30", "q": "A fund charges 1% a year. After 30 years, what share of the final amount has the fee taken?",
         "options": ["About 1%", "About 11%", "About %d%%" % round(fee)], "right": 2,
         "before": _spec("Growth before fees", [_s([[y, round(10000 * 1.07 ** y)] for y in range(31)], "brand", "area", "No fee")], "money"), "before_title": "10,000 growing 7% a year before fees",
         "after": _spec("Growth with and without a 1% fee", [_s([[y, round(10000 * 1.07 ** y)] for y in range(31)], "muted", "line", "No fee", True), _s([[y, round(10000 * (1.07 * 0.99) ** y)] for y in range(31)], "brand", "area", "1% fee")], "money"), "after_title": "10,000 at 7%, with and without the fee",
         "answer": "%.0f%%: each year keeps 99%% of the balance, and 0.99 multiplied by itself 30 times is %.3f." % (fee, 0.99 ** 30),
         "why": "The answer does not depend on the return. The fee is taken from the whole balance, every year, in good years and bad.",
         "sources": [{"label": "The arithmetic is on the page; the SEC explains it too: How fees and expenses affect your portfolio", "url": "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/updated-investor-bulletin-how-fees-expenses-affect"}], "note": "Invented example: one deposit, 7% a year before fees, no taxes, no inflation."},
        {"id": "bonds-2022", "q": "In 2022 stocks lost %.0f%%. What did 10-year Treasury bonds, the usual cushion, do?" % -H.S[2022],
         "options": ["Gained about 9%", "Lost about %d%%" % round(-H.BOND[2022]), "Lost about 3%"], "right": 1,
         "before": _spec("Treasury bonds to 2021", [_bars(H.BOND, 1990, 2021)], "pct", zero=True), "before_title": "10-year Treasury bonds, return by year, up to 2021",
         "after": _spec("Treasury bonds", [_bars(H.BOND)], "pct", zero=True), "after_title": "The whole record: 10-year Treasury bonds by year",
         "answer": "They lost %.1f%%, their worst year in this record." % -H.BOND[2022],
         "why": "When rates jump, existing bonds lose value: a rule of thumb is duration times the change in yield. Bonds cushion recessions better than they cushion inflation."},
        {"id": "two-bonds", "q": "2008: stocks lost %.0f%%. Treasury bonds gained %.0f%%. What about bonds of medium-quality companies (Baa)?" % (-H.S[2008], bond08),
         "options": ["Lost about %d%%" % round(-corp08), "Gained about 20% too", "Lost about 37% too"], "right": 0,
         "before": _spec("Treasury bonds", [_bars(H.BOND, 1998, 2008)], "pct", zero=True), "before_title": "10-year Treasury bonds, return by year",
         "after": _spec("Corporate bonds", [_bars(H.CORP, 1998, 2012)], "pct", zero=True), "after_title": "Baa corporate bonds, return by year",
         "answer": "They lost %.1f%%, and gained %.1f%% the year after." % (-corp08, H.CORP[2009]),
         "why": "\"Bonds\" is not one thing. Lending to a government and lending to a stretched company behave very differently in a panic."},
        {"id": "gold-1981", "q": "Someone bought gold at the start of 1981, after its famous rise, and kept it for twenty years. How much of its buying power was left?",
         "options": ["About %d%%" % round(gold), "About 80%", "About 150%"], "right": 0,
         "before": _spec("Gold to 1980", [_s(H.line(H.GOLD, 1971, 1980, 100.0, H.INFL), "brand", "area")]), "before_title": "Gold after inflation, 100 at the start of 1971",
         "after": _spec("Gold after inflation", [_s(H.line(H.GOLD, 1971, M.LAST, 100.0, H.INFL), "brand", "area")]), "after_title": "The same line up to %d" % M.LAST,
         "answer": "About %d%%. Later it recovered: 2025 alone returned %.0f%%." % (round(gold), H.GOLD[2025]),
         "why": "What an asset did just before you noticed it is the least useful part of its chart. Gold pays no interest or dividend, so the whole return is the price."},
        {"id": "homes-real", "q": "US home prices rose from 100 to over %s since 1928. How much is that a year after inflation?" % "{:,}".format(int(100 * H.growth(H.HOME, M.FIRST, n) // 100 * 100)),
         "options": ["About %.0f%%" % home, "About 4%", "About 7%"], "right": 0,
         "before": _spec("Home prices", [_s(H.line(H.HOME, M.FIRST, M.LAST), "brand", "area")]), "before_title": "US home prices, 100 at the start of 1928, not adjusted",
         "after": _spec("Home prices after inflation", [_s(H.line(H.HOME, M.FIRST, M.LAST, 100.0, H.INFL), "brand", "area")]), "after_title": "The same prices after inflation",
         "answer": "%.1f%% a year." % home, "note": "A price index: no rent, no repairs, no interest, no taxes.",
         "why": "A price index leaves out the largest part of the return from a home, the rent you don't pay, and the largest costs too. It answers a smaller question than people think."},
        {"id": "sixty-worst", "q": "The deepest fall of an all-stock portfolio, at year ends, was %.0f%%. What was it for 60%% stocks and 40%% Treasury bonds?" % -f100,
         "options": ["About 11%", "About %d%%" % round(-f60), "About 62%"], "right": 1,
         "before": _spec("Stocks by year", [_bars(H.S)], "pct", zero=True), "before_title": "US stocks, return by year",
         "after": _spec("60/40 by year", [_bars(m60)], "pct", zero=True), "after_title": "60/40, return by year (put back to the split yearly)",
         "answer": "%.0f%%, from the end of 1928 to the end of 1932. Its growth over the whole record was %.1f%% a year against %.1f%% for stocks alone." % (-f60, H.per_year(H.growth(m60, M.FIRST, n), n), comp),
         "why": "Bonds bought a shallower fall and cost some growth. Falls inside a year were deeper than these year-end numbers show."},
        {"id": "seventies", "q": "From 1969 to 1978 stocks returned %d%% in all, dividends included. What happened to their buying power?" % round(100 * (H.growth(H.S, 1969, 10) - 1)),
         "options": ["It rose a little", "It stayed the same", "It fell by more than a quarter"], "right": 2,
         "before": _spec("Stocks 1969 to 1978", [_s(H.line(H.S, 1969, 1978), "brand", "area")]), "before_title": "100 dollars in stocks, 1969 to 1978",
         "after": _spec("Before and after inflation", [_s(H.line(H.S, 1969, 1978), "muted", "line", "In money", True), _s(H.line(H.S, 1969, 1978, 100.0, H.INFL), "brand", "area", "In buying power")]), "after_title": "In money and in buying power",
         "answer": "It fell %d%%, because prices rose %d%%." % (round(-sev), round(100 * (H.growth(H.INFL, 1969, 10) - 1))),
         "why": "A crash you can see in the newspaper. This kind of loss you have to calculate."},
        {"id": "back-1929", "q": "A sum went into US stocks at the start of 1929 with all dividends put back in. At which year end was it back above its start for good, in money?",
         "options": ["The end of 1932", "The end of %d" % (1929 + back_n - 1), "The end of 1954"], "right": 1,
         "before": _spec("Stocks 1929 to 1931", [_s(H.line(H.S, 1929, 1931), "bad", "area")]), "before_title": "100 dollars from the start of 1929 to the end of 1931",
         "after": _spec("Stocks from 1929", [_s(H.line(H.S, 1929, 1955), "muted", "line", "In money", True), _s(H.line(H.S, 1929, 1955, 100.0, H.INFL), "brand", "area", "In buying power")]), "after_title": "The way back, 1929 to 1955",
         "answer": "The end of %d in money, and the end of %d in buying power. At the end of 1936 it was even for a moment, just before the next crash." % (1929 + back_n - 1, 1929 + back_r - 1),
         "why": "You often read 1954: that is the price index alone, without dividends. The definition decides the answer, so ask for it."},
        {"id": "hot-prices", "q": "In %d years prices rose more than 5%%. In how many of them did stocks keep up with prices?" % len(hot),
         "options": ["%d" % (len(hot) - len(hot_bad)), "%d" % len(hot_bad), "All of them"], "right": 0,
         "before": _spec("Inflation by year", [_bars(H.INFL)], "pct", zero=True), "before_title": "US inflation by year",
         "after": _spec("Stocks minus inflation in those years", [_s([[y, round(H.S[y] - H.INFL[y], 2)] for y in hot], "brand", "bars")], "pct", zero=True), "after_title": "Stocks minus inflation, in the years above 5%",
         "answer": "%d of %d. In the other %d years stocks lost buying power." % (len(hot) - len(hot_bad), len(hot), len(hot_bad)),
         "why": "Over decades companies can raise their prices, and stocks have outrun inflation. In the hot years themselves they often did not."},
        {"id": "lost-decade", "q": "Stocks lost %d%% in all from 2000 to 2009. What did 10-year Treasury bonds do?" % round(-lost_dec),
         "options": ["Lost about 20%", "Stayed flat", "Gained about %d%%" % round(bond_dec)], "right": 2,
         "before": _spec("Stocks 2000 to 2009", [_s(H.line(H.S, 2000, 2009), "brand", "area")]), "before_title": "100 dollars in stocks, 2000 to 2009",
         "after": _spec("Stocks and bonds 2000 to 2009", [_s(H.line(H.S, 2000, 2009), "muted", "line", "Stocks", True), _s(H.line(H.BOND, 2000, 2009), "brand", "area", "Treasury bonds")]), "after_title": "Stocks and bonds, 2000 to 2009",
         "answer": "Gained %d%%. In the ten years before and after, stocks won by a wide margin." % round(bond_dec),
         "why": "Ten years is long enough to give up on a mix and short enough to be the wrong ten years to judge it by."},
        {"id": "bonds-lead", "q": "In how many of the %d years did Treasury bonds do better than stocks?" % n,
         "options": ["12", "%d" % len(lead), "58"], "right": 1,
         "before": _spec("Growth of stocks and bonds", [_s(H.line(H.S, M.FIRST, M.LAST), "brand", "line", "Stocks"), _s(H.line(H.BOND, M.FIRST, M.LAST), "ink", "line", "Treasury bonds")], log=True), "before_title": "100 dollars from 1928, each gridline ten times the last",
         "after": _spec("Stocks minus bonds by year", [_s([[y, round(H.S[y] - H.BOND[y], 2)] for y in H.YEARS], "brand", "bars")], "pct", zero=True), "after_title": "Stocks minus Treasury bonds, by year",
         "answer": "%d, more than one year in three." % len(lead),
         "why": "The two lines end worlds apart, and yet the slower one often leads. A gap built over a century is hard to feel in any single year."},
        {"id": "saver-30", "q": "Someone put 1,000 a year into US stocks at the start of each of the last 30 years, straight through two crashes. 30,000 went in. About how much was there at the end of %d?" % M.LAST,
         "options": ["About 62,000", "About 95,000", "About {:,}".format(int(round(save, -3)))], "right": 2,
         "before": _spec("Stocks by year", [_bars(H.S, M.LAST - 29, M.LAST)], "pct", zero=True), "before_title": "US stocks, return by year, the last 30 years",
         "answer": "About {:,}, before fees, taxes and inflation.".format(int(round(save, -2))),
         "why": "Money added after a fall bought more shares. That worked because prices recovered, which they did here, and which nobody could promise at the time."},
        {"id": "great-years", "q": "How many of the %d years returned more than 20%%?" % n,
         "options": ["11", "19", "%d" % len(big_up)], "right": 2,
         "before": _spec("Stocks", [_s(H.line(H.S, M.FIRST, M.LAST), "brand", "line")], log=True), "before_title": "100 dollars in stocks, each gridline ten times the last",
         "after": _spec("Stocks by year", [_bars(H.S)], "pct", zero=True), "after_title": "US stocks, return by year",
         "answer": "%d: more than one year in three. Losing years: %d." % (len(big_up), len(down)),
         "why": "Very good years are common, and so are bad ones. The quiet middle is the rare part."},
        {"id": "cash-loses", "q": "In how many of the %d years did Treasury bills fail to keep up with prices?" % n,
         "options": ["6", "%d" % len(cash), "71"], "right": 1,
         "before": _spec("Treasury bills by year", [_bars(H.BILL)], "pct", zero=True), "before_title": "3-month Treasury bills, return by year: never a loss in money",
         "after": _spec("Bills minus inflation", [_s([[y, round(H.BILL[y] - H.INFL[y], 2)] for y in H.YEARS], "brand", "bars")], "pct", zero=True), "after_title": "Treasury bills minus inflation, by year",
         "answer": "%d years." % len(cash),
         "why": "Cash protects against a sudden fall and slowly leaks when prices rise faster than interest. Both facts are true at once."},
    ]


ITEMS: list = [dict({"sources": [DAM], "note": NOTE}, **x) for x in _items()]
