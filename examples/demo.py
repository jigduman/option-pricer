"""
Quick demo. Run from the project root with:  python examples/demo.py
"""

from miniquant import EuropeanOption, MarketData, greeks


def main():
    opt = EuropeanOption("AAPL", strike=200, expiry=0.5, option_type="call")
    mkt = MarketData(spot=200, rate=0.05, vol=0.25, div_yield=0.0)

    g = greeks(opt, mkt)
    print(f"Option : {opt.option_type} {opt.underlying}  K={opt.strike}  T={opt.expiry}y")
    print(f"Price  : {g['price']:8.4f}")
    print(f"Delta  : {g['delta']:8.4f}")
    print(f"Gamma  : {g['gamma']:8.4f}")
    print(f"Vega   : {g['vega'] / 100:8.4f}  (per 1% vol)")
    print(f"Theta  : {g['theta'] / 365:8.4f}  (per day)")
    print(f"Rho    : {g['rho'] / 100:8.4f}  (per 1% rate)")


if __name__ == "__main__":
    main()
