"""
Black-Scholes-Merton closed-form pricing and greeks.

Each function takes (instrument, market) and returns one risk measure. This mirrors
GS Quant's RiskMeasure idea: Price, Delta, Gamma... are all just sensitivities of
the same instrument under the same market.
"""

from math import log, sqrt, exp
from scipy.stats import norm

from .instruments import EuropeanOption, MarketData

_N = norm.cdf      # standard normal CDF   N(x)
_phi = norm.pdf    # standard normal PDF   phi(x)


def _d1_d2(opt: EuropeanOption, mkt: MarketData):
    S, K, T = mkt.spot, opt.strike, opt.expiry
    r, q, sig = mkt.rate, mkt.div_yield, mkt.vol
    d1 = (log(S / K) + (r - q + 0.5 * sig**2) * T) / (sig * sqrt(T))
    d2 = d1 - sig * sqrt(T)
    return d1, d2


def price(opt: EuropeanOption, mkt: MarketData) -> float:
    """Present value of the option."""
    S, K, T = mkt.spot, opt.strike, opt.expiry
    r, q = mkt.rate, mkt.div_yield
    d1, d2 = _d1_d2(opt, mkt)
    if opt.option_type == "call":
        return S * exp(-q * T) * _N(d1) - K * exp(-r * T) * _N(d2)
    return K * exp(-r * T) * _N(-d2) - S * exp(-q * T) * _N(-d1)


def delta(opt: EuropeanOption, mkt: MarketData) -> float:
    """d(price)/d(spot) — P&L per $1 move in the underlying."""
    d1, _ = _d1_d2(opt, mkt)
    q, T = mkt.div_yield, opt.expiry
    if opt.option_type == "call":
        return exp(-q * T) * _N(d1)
    return exp(-q * T) * (_N(d1) - 1)


def gamma(opt: EuropeanOption, mkt: MarketData) -> float:
    """d(delta)/d(spot) — curvature. Identical for calls and puts."""
    d1, _ = _d1_d2(opt, mkt)
    S, T, sig, q = mkt.spot, opt.expiry, mkt.vol, mkt.div_yield
    return exp(-q * T) * _phi(d1) / (S * sig * sqrt(T))


def vega(opt: EuropeanOption, mkt: MarketData) -> float:
    """d(price)/d(vol), per 1.00 of vol. Divide by 100 for 'per 1% vol'."""
    d1, _ = _d1_d2(opt, mkt)
    S, T, q = mkt.spot, opt.expiry, mkt.div_yield
    return S * exp(-q * T) * _phi(d1) * sqrt(T)


def theta(opt: EuropeanOption, mkt: MarketData) -> float:
    """d(price)/d(time), per YEAR. Divide by 365 for 'per calendar day'."""
    S, K, T = mkt.spot, opt.strike, opt.expiry
    r, q, sig = mkt.rate, mkt.div_yield, mkt.vol
    d1, d2 = _d1_d2(opt, mkt)
    term1 = -exp(-q * T) * S * _phi(d1) * sig / (2 * sqrt(T))
    if opt.option_type == "call":
        return term1 - r * K * exp(-r * T) * _N(d2) + q * S * exp(-q * T) * _N(d1)
    return term1 + r * K * exp(-r * T) * _N(-d2) - q * S * exp(-q * T) * _N(-d1)


def rho(opt: EuropeanOption, mkt: MarketData) -> float:
    """d(price)/d(rate), per 1.00 of rate. Divide by 100 for 'per 1%'."""
    K, T, r = opt.strike, opt.expiry, mkt.rate
    _, d2 = _d1_d2(opt, mkt)
    if opt.option_type == "call":
        return K * T * exp(-r * T) * _N(d2)
    return -K * T * exp(-r * T) * _N(-d2)


def greeks(opt: EuropeanOption, mkt: MarketData) -> dict:
    """Convenience: all risk measures at once."""
    return {
        "price": price(opt, mkt),
        "delta": delta(opt, mkt),
        "gamma": gamma(opt, mkt),
        "vega": vega(opt, mkt),
        "theta": theta(opt, mkt),
        "rho": rho(opt, mkt),
    }
