"""Small sums on the yearly record (market_data.py), shared by the charts, the myth cards and their tests."""
from . import market_data as M

S, BILL, BOND, CORP, HOME, GOLD, INFL = [M.col(c) for c in M.COLS]
YEARS = list(range(M.FIRST, M.LAST + 1))


def growth(series, first, n, minus=None):
    """What 1 becomes over n years from the start of `first`; minus = divide by the growth of that series (inflation)."""
    v = 1.0
    for y in range(first, first + n):
        v *= 1 + series[y] / 100.0
        if minus:
            v /= 1 + minus[y] / 100.0
    return v


def per_year(total, n):
    return 100 * (total ** (1.0 / n) - 1)


def windows(n, first=M.FIRST):
    return range(first, M.LAST - n + 2)


def line(series, first, last, start=100.0, minus=None):
    """[[year, value]] at each year end, beginning with `start` at the end of the year before."""
    v, out = start, [[first - 1, start]]
    for y in range(first, last + 1):
        v *= 1 + series[y] / 100.0
        if minus:
            v /= 1 + minus[y] / 100.0
        out.append([y, round(v, 2)])
    return out


def mix(share):
    """Yearly returns of stocks/bonds put back to the split every year; share = stocks in percent."""
    return {y: (share * S[y] + (100 - share) * BOND[y]) / 100.0 for y in YEARS}


def worst_fall(series, first=M.FIRST, last=M.LAST):
    v = peak = 1.0
    worst = 0.0
    for y in range(first, last + 1):
        v *= 1 + series[y] / 100.0
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    return 100 * worst


def years_back(series, first, minus=None):
    """Year ends until a sum put in at the start of `first` is back for good above its start, or None."""
    vals = [v for _, v in line(series, first, M.LAST, 1.0, minus)][1:]
    below = [i for i, v in enumerate(vals) if v < 1]
    return (below[-1] + 2) if below else 0
