# miniquant

A tiny derivatives pricing library, built from scratch to learn quant finance.
Closed-form Black-Scholes-Merton pricing and greeks for European options.

The design deliberately echoes GS Quant: an **instrument** describes the contract,
a **market** describes the world, and **pricing functions** are risk measures that
combine the two.

## Project layout

```
option-pricer/
├── pyproject.toml          # project + dependencies
├── miniquant/
│   ├── __init__.py         # public API
│   ├── instruments.py      # EuropeanOption, MarketData
│   └── pricing.py          # price, delta, gamma, vega, theta, rho
├── tests/
│   └── test_pricing.py     # parity, reference value, finite-difference checks
└── examples/
    └── demo.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"            # editable install + dev tools
```

## Use it

```bash
python examples/demo.py            # see a price and greeks
pytest                             # run the tests
```

```python
from miniquant import EuropeanOption, MarketData, greeks

opt = EuropeanOption("AAPL", strike=200, expiry=0.5, option_type="call")
mkt = MarketData(spot=200, rate=0.05, vol=0.25)
print(greeks(opt, mkt))
```

## Next steps

- Implied volatility solver (invert the pricer)
- Pull real option chains with `yfinance` and compare model vs market
- Monte Carlo pricer that converges to the closed-form price
- Plot the volatility smile across strikes
