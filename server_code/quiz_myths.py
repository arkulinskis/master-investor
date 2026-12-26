"""Myth cards: common beliefs, tested. verdict 0 = holds up, 1 = mixed, 2 = doesn't hold up.
Numbers come from history_math / market_data at load time, or from the study named in `source`.
`limits` says what the test can't show. No card tells anyone what to do."""
from . import history_math as H
from . import market_data as M

OPTIONS = ["It holds up", "Mixed", "It doesn't hold up"]
DAM = {"label": M.SOURCE, "url": M.SOURCE_URL}
US = "US data, one country with a good century. Calendar years, dividends in, fees and taxes left out."


def _bars(series, first=M.FIRST, last=M.LAST):
    return [[y, series[y]] for y in range(first, last + 1)]


def _items():
    ten = list(H.windows(10))
    beat = len([a for a in ten if H.growth(H.S, a, 10) > H.growth(H.BILL, a, 10)])
    lost = len([a for a in ten if H.growth(H.S, a, 10) < 1])
    lost_real = len([a for a in ten if H.growth(H.S, a, 10, H.INFL) < 1])
    down = [y for y in H.YEARS if H.S[y] < 0]
    nxt = [H.S[y + 1] for y in down if y < M.LAST]
    allavg = sum(H.S.values()) / len(H.S)
    great = [y for y in H.YEARS if H.S[y] > 25 and y < M.LAST]
    after_great = [H.S[y + 1] for y in great]
    up_all = len([y for y in H.YEARS if H.S[y] > 0])
    cash_y = len([y for y in H.YEARS if H.BILL[y] < H.INFL[y]])
    cash_10 = len([a for a in ten if H.growth(H.BILL, a, 10, H.INFL) < 1])
    gten = list(H.windows(10, 1973))
    gold_beat = len([a for a in gten if H.growth(H.GOLD, a, 10, H.INFL) > 1])
    gold_81 = H.growth(H.GOLD, 1981, 20, H.INFL)
    bonds_up = len([y for y in down if H.BOND[y] > 0])
    both = [y for y in down if H.BOND[y] <= 0]
    m60 = H.mix(60)
    since = H.growth(m60, 2023, M.LAST - 2022)
    loss60 = len([a for a in ten if H.growth(m60, a, 10) < 1])
    real60 = len([a for a in ten if H.growth(m60, a, 10, H.INFL) < 1])
    wait = len([y for y in H.YEARS if H.S[y] > H.BILL[y]])
    tw = list(H.windows(20))
    homes = len([a for a in tw if H.growth(H.HOME, a, 20) > H.growth(H.S, a, 20)])
    n = len(H.YEARS)
    total = H.growth(H.S, M.FIRST, n)
    ranked = sorted(H.S.values(), reverse=True)

    def without(cut):
        v = total
        for r in cut:
            v /= 1 + r / 100.0
        return H.per_year(v, n)
    miss_best, miss_worst, full = without(ranked[:5]), without(ranked[-5:]), H.per_year(total, n)

    return [
        {"id": "ten-years", "claim": "If you wait ten years, stocks always win.", "verdict": 1,
         "found": "Stocks beat Treasury bills in %d of %d ten-year stretches since 1928. In %d of them stocks lost money, and in %d they lost buying power." % (beat, len(ten), lost, lost_real),
         "why": "Time has helped a lot, and it is not a guarantee. The bad stretches mostly started just before a crash or before high inflation.",
         "limits": US, "source": DAM,
         "chart": {"label": "Return per year over the ten years that start in each year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[a, round(H.per_year(H.growth(H.S, a, 10), 10), 2)] for a in ten], "kind": "bars", "tone": "brand"}]},
         "title": "Stocks, return per year over ten years, by first year"},
        {"id": "bad-year-next", "claim": "After a bad year for stocks, the next one is usually bad too.", "verdict": 2,
         "found": "Stocks fell in %d of %d years. The year after was up %d times, and returned %.1f%% on average. An ordinary year returned %.1f%%." % (len(down), n, len([x for x in nxt if x > 0]), sum(nxt) / len(nxt), allavg),
         "why": "A yearly fall said very little about the next year. The exceptions are the ones people remember: 1930 to 1932, 1940 to 1941, 1974, 2001 to 2002.",
         "limits": US + " Only %d down years, so the averages are rough." % len(down), "source": DAM,
         "chart": {"label": "Return in the year after each down year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y + 1, H.S[y + 1]] for y in down if y < M.LAST], "kind": "bars", "tone": "brand"}]},
         "title": "What stocks returned in the year after each down year"},
        {"id": "fall-is-due", "claim": "After a great year, a fall is due.", "verdict": 2,
         "found": "After the %d years above 25%%, the next year was up %d times (%d%%). Over all years it was %d%%. The average next year was %.1f%% against %.1f%% normally." % (
             len(great), len([x for x in after_great if x > 0]), round(100 * len([x for x in after_great if x > 0]) / len(great)), round(100 * up_all / n), sum(after_great) / len(great), allavg),
         "why": "A little lower than usual, and still up about two times in three. A great year did not make a fall the likely outcome.",
         "limits": US + " With %d cases, the small difference could be chance." % len(great), "source": DAM,
         "chart": {"label": "Return in the year after each year above 25%", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y + 1, H.S[y + 1]] for y in great], "kind": "bars", "tone": "brand"}]},
         "title": "What stocks returned in the year after a great one"},
        {"id": "cash-is-safe", "claim": "Cash is the safe choice.", "verdict": 1,
         "found": "Treasury bills never had a losing year in money. They bought less at the end of %d of %d years, and after %d of %d ten-year stretches." % (cash_y, n, cash_10, len(ten)),
         "why": "Safe from what? From a sudden fall, yes. From prices rising over many years, about half of the time. Money needed soon and money needed in thirty years face different risks.",
         "limits": "US 3-month Treasury bills. A bank account may pay less or more. Taxes left out.", "source": DAM,
         "chart": {"label": "Treasury bills minus inflation, by year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y, round(100 * ((1 + H.BILL[y] / 100) / (1 + H.INFL[y] / 100) - 1), 2)] for y in H.YEARS], "kind": "bars", "tone": "brand"}]},
         "title": "Treasury bills after inflation, by year"},
        {"id": "gold-inflation", "claim": "Gold protects you against inflation.", "verdict": 1,
         "found": "Since 1973 gold beat rising prices in %d of %d ten-year stretches. Money put into gold at the start of 1981 bought %d%% less twenty years later." % (gold_beat, len(gten), round(100 * (1 - gold_81))),
         "why": "Over very long periods gold has kept up with prices. Over the ten or twenty years that matter to one person, it has been anything from superb to terrible.",
         "limits": "US dollars. The gold price was fixed by governments before the 1970s, so earlier years prove nothing. Storage costs left out.", "source": DAM,
         "chart": {"label": "Gold in today's money, 1973 to 2025, 100 at the start", "x_fmt": "num", "y_fmt": "num",
                   "series": [{"points": H.line(H.GOLD, 1973, M.LAST, 100.0, H.INFL), "kind": "area", "tone": "brand"}]},
         "title": "100 in gold after inflation, from the start of 1973"},
        {"id": "bonds-rise", "claim": "When stocks fall, bonds rise.", "verdict": 1,
         "found": "In %d of the %d years when stocks fell, 10-year Treasury bonds gained. In %s they fell together." % (bonds_up, len(down), ", ".join(str(y) for y in both[:-1]) + " and " + str(both[-1])),
         "why": "Often, not always. Bonds failed as a cushion when the trouble was rising interest rates or a credit panic, as in 2022 and 1931.",
         "limits": US + " Government bonds only: in 2008 corporate bonds fell %.1f%% while Treasuries gained %.1f%%." % (-H.CORP[2008], H.BOND[2008]), "source": DAM,
         "chart": {"label": "Treasury bond returns in the years stocks fell", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y, H.BOND[y]] for y in down], "kind": "bars", "tone": "brand"}]},
         "title": "10-year Treasury bonds in every year that stocks fell"},
        {"id": "sixty-forty", "claim": "The 60/40 mix died in 2022.", "verdict": 2,
         "found": "2022 was its third-worst year on record (%.1f%%). From 2023 to %d it then gained %d%%. It has not lost money over any ten-year stretch since 1928, though in %d of %d it lost buying power." % (m60[2022], M.LAST, round(100 * (since - 1)), real60, len(ten)),
         "why": "One terrible year is within the range this mix has always had. The bigger weakness is long inflation, as in the 1970s, not one bad year." + ("" if loss60 == 0 else " "),
         "limits": US + " Put back to 60/40 once a year.", "source": DAM,
         "chart": {"label": "60% stocks and 40% Treasury bonds, return by year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y, round(m60[y], 2)] for y in H.YEARS], "kind": "bars", "tone": "brand"}]},
         "title": "60% stocks, 40% Treasury bonds, by year"},
        {"id": "wait-for-dip", "claim": "Better to wait for a dip than to invest a sum now.", "verdict": 2,
         "found": "In %d of %d years stocks returned more than Treasury bills, so a year of waiting cost money about two times in three. Vanguard found the same for spreading a sum over a few months: all at once ended ahead about two thirds of the time." % (wait, n),
         "why": "Waiting won in the other third, and those are the years people talk about. Spreading a sum out is a way to feel less regret, and it has a price on average.",
         "limits": US + " Vanguard's study used world stocks, 1976 to 2022.", "source": DAM,
         "source2": {"label": "Vanguard: Cost averaging, invest now or temporarily hold your cash? (2023)", "url": "https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf"},
         "chart": {"label": "Stocks minus Treasury bills, by year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": [[y, round(H.S[y] - H.BILL[y], 2)] for y in H.YEARS], "kind": "bars", "tone": "brand"}]},
         "title": "What a year of waiting in Treasury bills gave up, by year"},
        {"id": "homes-win", "claim": "A home is always a better investment than stocks.", "verdict": 1,
         "found": "By price alone, homes beat stocks in %d of %d twenty-year stretches in the US. A study of 16 countries that also counts rent found that housing returned about as much as stocks, with smaller swings." % (homes, len(tw)),
         "why": "It depends on what you count. A price index leaves out the rent you save, and also repairs, tax, interest and the risk of owning one house in one street.",
         "limits": "The chart is a US price index: no rent, no upkeep, no mortgage.", "source": DAM,
         "source2": {"label": "Jorda, Knoll, Kuvshinov, Schularick and Taylor: The Rate of Return on Everything (NBER)", "url": "https://www.nber.org/papers/w24112"},
         "chart": {"label": "Home prices after inflation, 100 at the start of 1928", "x_fmt": "num", "y_fmt": "num",
                   "series": [{"points": H.line(H.HOME, M.FIRST, M.LAST, 100.0, H.INFL), "kind": "area", "tone": "brand"}]},
         "title": "US home prices after inflation, 100 at the start of 1928"},
        {"id": "best-days", "claim": "If you miss the best moments, your return is ruined.", "verdict": 1,
         "found": "All %d years: %.1f%% a year. Without the best five: %.1f%%. Without the worst five: %.1f%%." % (n, full, miss_best, miss_worst),
         "why": "True, and only half of the story: missing the worst moments would help just as much. Nobody has shown a reliable way to know which is which in advance, and that is the real point.",
         "limits": US + " Whole years here; the famous version of this claim uses single days.", "source": DAM,
         "chart": {"label": "Stocks, return by year", "x_fmt": "num", "y_fmt": "pct", "zero": True,
                   "series": [{"points": _bars(H.S), "kind": "bars", "tone": "brand"}]},
         "title": "Stocks, return by year"},
        {"id": "managers-beat", "claim": "Most professional fund managers beat the market.", "verdict": 2,
         "found": "In 2025, 79% of actively managed large-company funds in the US did worse than the S&P 500, after fees. The year before it was 65%.",
         "why": "The managers together are most of the market, so before fees they earn about the market's return, and after fees less. Some do beat it. The hard part is naming them in advance.",
         "limits": "US large-company funds. The share differs by market and by year. Published by S&P, which also sells the index.",
         "source": {"label": "S&P Dow Jones Indices: SPIVA U.S. Scorecard, year-end 2025", "url": "https://www.spglobal.com/spdji/en/spiva/article/spiva-us-year-end-2025/"}},
        {"id": "day-trading", "claim": "With enough practice, day trading pays the bills.", "verdict": 2,
         "found": "Of the people who began day trading stock-index futures in Brazil between 2013 and 2015 and kept at it for more than 300 days, 97% lost money. 1.1% earned more than the minimum wage.",
         "why": "The researchers also looked for learning: results did not improve with experience.",
         "limits": "One country, one product, three years of beginners. Other studies differ in the exact share, not in the direction.",
         "source": {"label": "Chague, De-Losso and Giovannetti: Day Trading for a Living? (2020)", "url": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101"}},
    ]


ITEMS: list = [{"id": m["id"], "q": m["claim"], "options": OPTIONS, "right": m["verdict"], "answer": m["found"], "why": m["why"],
          "limits": m["limits"], "sources": [s for s in (m["source"], m.get("source2")) if s],
          "after": m.get("chart"), "after_title": m.get("title", "")} for m in _items()]
