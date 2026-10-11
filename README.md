# Black–Scholes–Merton Option Pricer

A Python library for pricing European calls and puts and calculating Delta, Gamma, Vega, Theta, and Rho. Built as a quantitative finance learning project.

[Author profile](https://github.com/jigduman) · [All projects](https://github.com/jigduman/jigduman/blob/main/PROJECTS.md)

## Features

- Closed-form Black–Scholes–Merton prices with a continuous dividend yield.
- Separate `EuropeanOption` and `MarketData` objects.
- Individual risk measures and a combined `greeks()` interface.
- Batch pricing from CSV, with example input and output files.
- Tests for reference prices, put-call parity, and finite-difference sensitivity checks.

## Setup

Run from the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
```

## Examples

```bash
python examples/demo.py
python examples/price_from_file.py
python -m pytest
```

```python
from miniquant import EuropeanOption, MarketData, greeks

option = EuropeanOption("AAPL", strike=200, expiry=0.5, option_type="call")
market = MarketData(spot=200, rate=0.05, vol=0.25)
print(greeks(option, market))
```

The batch example reads `examples/options.csv` and writes `examples/options_priced.csv`. Required columns are `underlying`, `option_type`, `spot`, `strike`, `expiry`, and `vol`; `rate` defaults to 0.05 when omitted.

## Units and assumptions

Expiry is measured in years. Rates, volatility, and dividend yield use decimals. Vega and Rho are reported per 1.00 change; divide by 100 for a one-percentage-point change. Theta is annual; divide by 365 for a calendar-day approximation.

The model applies to European exercise with constant volatility and rates. It does not model American early exercise or discrete dividends. Implied-volatility solving, market-chain comparisons, Monte Carlo pricing, and volatility-smile plots are planned extensions.

## Repository guide

| Path | Purpose |
| --- | --- |
| `miniquant/instruments.py` | Contract and market-data objects |
| `miniquant/pricing.py` | Pricing and Greeks |
| `examples/` | Single-option and batch-pricing examples |
| `tests/test_pricing.py` | Calculation checks |
