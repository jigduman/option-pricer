"""
Tests double as lessons. The interesting ones here:

  * put-call parity      — a no-arbitrage identity every pricer must satisfy
  * a textbook value     — anchors the formula against a known number
  * finite-difference    — confirms each analytic greek really IS the derivative
                           of price, by bumping an input and re-pricing

Run from the project root with:  pytest
"""

import math
import pytest

from miniquant import EuropeanOption, MarketData
from miniquant import price, delta, gamma, vega


def make(opt_type="call", strike=100.0):
    opt = EuropeanOption("TEST", strike=strike, expiry=1.0, option_type=opt_type)
    mkt = MarketData(spot=100.0, rate=0.05, vol=0.20, div_yield=0.0)
    return opt, mkt


def test_textbook_call_value():
    # S=K=100, T=1, r=5%, vol=20%, no dividends -> well-known ~10.4506
    opt, mkt = make("call")
    assert price(opt, mkt) == pytest.approx(10.4506, abs=1e-3)


def test_put_call_parity():
    # C - P == S*e^(-qT) - K*e^(-rT)
    call, mkt = make("call")
    put = EuropeanOption("TEST", strike=100.0, expiry=1.0, option_type="put")
    lhs = price(call, mkt) - price(put, mkt)
    rhs = mkt.spot * math.exp(-mkt.div_yield * call.expiry) \
        - call.strike * math.exp(-mkt.rate * call.expiry)
    assert lhs == pytest.approx(rhs, abs=1e-9)


def test_call_delta_in_unit_interval():
    opt, mkt = make("call")
    assert 0.0 <= delta(opt, mkt) <= 1.0


def test_gamma_is_positive():
    opt, mkt = make("call")
    assert gamma(opt, mkt) > 0


def test_delta_matches_finite_difference():
    # Analytic delta should match (price up - price down) / (2*bump)
    opt, mkt = make("call")
    h = 1e-4
    up = MarketData(mkt.spot + h, mkt.rate, mkt.vol, mkt.div_yield)
    down = MarketData(mkt.spot - h, mkt.rate, mkt.vol, mkt.div_yield)
    fd = (price(opt, up) - price(opt, down)) / (2 * h)
    assert delta(opt, mkt) == pytest.approx(fd, abs=1e-6)


def test_vega_matches_finite_difference():
    opt, mkt = make("call")
    h = 1e-4
    up = MarketData(mkt.spot, mkt.rate, mkt.vol + h, mkt.div_yield)
    down = MarketData(mkt.spot, mkt.rate, mkt.vol - h, mkt.div_yield)
    fd = (price(opt, up) - price(opt, down)) / (2 * h)
    assert vega(opt, mkt) == pytest.approx(fd, abs=1e-4)


def test_rejects_bad_option_type():
    with pytest.raises(ValueError):
        EuropeanOption("TEST", strike=100.0, expiry=1.0, option_type="banana")
