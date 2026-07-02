"""
Batch-price a file of options.

Reads a CSV where each row is one option, prices every row, and writes the
results (price + greeks) to a new CSV.

Required columns: underlying, option_type, spot, strike, expiry, vol
Optional column:  rate   (defaults to 0.05 if missing)

Run from the project root:
    python examples/price_from_file.py
"""

import pandas as pd

from miniquant import EuropeanOption, MarketData, greeks

INPUT = "examples/options.csv"
OUTPUT = "examples/options_priced.csv"


def price_row(row):
    """Turn one row of the file into an option + market, then price it."""
    opt = EuropeanOption(
        underlying=row["underlying"],
        strike=row["strike"],
        expiry=row["expiry"],
        option_type=row["option_type"],
    )
    mkt = MarketData(spot=row["spot"], rate=row["rate"], vol=row["vol"])
    return pd.Series(greeks(opt, mkt))


def main():
    df = pd.read_csv(INPUT)

    # rate is optional — fill in a default if the column isn't there
    if "rate" not in df.columns:
        df["rate"] = 0.05

    # price every row; each call returns price + the greeks as new columns
    results = df.join(df.apply(price_row, axis=1))

    print(results.round(4).to_string(index=False))

    results.to_csv(OUTPUT, index=False)
    print(f"\nSaved -> {OUTPUT}")


if __name__ == "__main__":
    main()
