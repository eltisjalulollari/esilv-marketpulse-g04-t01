import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
)


def make_prices(closes, ticker="AAPL"):
    return [
        {"date": f"2024-01-0{i + 1}", "ticker": ticker, "close": close}
        for i, close in enumerate(closes)
    ]


def test_base_100_starts_at_100():
    result = calculate_base_100(make_prices([50.0, 55.0, 60.0]))
    assert result[0]["value"] == 100.0
    assert len(result) == 3


def test_base_100_empty_list_returns_empty():
    assert calculate_base_100([]) == []


def test_period_return_known_value():
    assert calculate_period_return(make_prices([100.0, 110.0])) == pytest.approx(10.0)


def test_align_series_no_common_dates():
    instrument = make_prices([100.0])
    benchmark = [{"date": "2023-12-31", "ticker": "SPX", "close": 4000.0}]
    assert align_series(instrument, benchmark) == ([], [])


def test_period_return_empty_list_raises():
    with pytest.raises(IndexError):
        calculate_period_return([])


def test_average_close():
    assert calculate_average_close(make_prices([10.0, 20.0, 30.0])) == pytest.approx(20.0)
