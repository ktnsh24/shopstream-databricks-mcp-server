"""Tests for forecast_revenue tool."""

import pytest
from unittest.mock import patch
from shopstream_mcp.tools.forecast_revenue import run


@patch("shopstream_mcp.tools.forecast_revenue.run_query")
def test_returns_forecast_rows(mock_run_query):
    mock_run_query.return_value = [
        {"forecast_date": "2026-05-11", "predicted_revenue": 5000.0,
         "lower_bound": 4500.0, "upper_bound": 5500.0}
    ]
    result = run(days_ahead=7)
    assert len(result) == 1
    assert "predicted_revenue" in result[0]


def test_days_ahead_out_of_range():
    with pytest.raises(ValueError, match="between 1 and 30"):
        run(days_ahead=0)

    with pytest.raises(ValueError, match="between 1 and 30"):
        run(days_ahead=31)
