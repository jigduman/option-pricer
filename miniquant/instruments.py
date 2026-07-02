"""
Instruments and market data — the 'what you hold' and 'what the world looks like'.

Splitting these out (instead of passing loose floats around) is the single most
important habit GS Quant teaches: an Instrument describes the contract, a pricing
context describes the market, and pricing functions combine the two.
"""

from dataclasses import dataclass


@dataclass
class EuropeanOption:
    """A vanilla European option: exercisable only at expiry."""
    underlying: str
    strike: float
    expiry: float            # time to expiry in YEARS (0.5 = 6 months)
    option_type: str         # 'call' or 'put'

    def __post_init__(self):
        if self.option_type not in ("call", "put"):
            raise ValueError("option_type must be 'call' or 'put'")
        if self.expiry <= 0:
            raise ValueError("expiry must be positive (in years)")


@dataclass
class MarketData:
    """The pricing context: everything about the market we need to value an option."""
    spot: float              # current price of the underlying
    rate: float              # continuously-compounded risk-free rate (0.05 = 5%)
    vol: float               # annualized volatility (0.20 = 20%)
    div_yield: float = 0.0   # continuous dividend yield
