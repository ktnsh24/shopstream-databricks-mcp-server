"""Tests for query_metrics tool."""

import pytest
from unittest.mock import patch
from shopstream_mcp.tools.query_metrics import run


@patch("shopstream_mcp.tools.query_metrics.run_query")
def test_total_revenue_returns_expected_keys(mock_run_query):
    mock_run_query.return_value = [{"value": 12345.67}]
    result = run("total_revenue", "2026-01-01", "2026-01-31")
    assert result["metric"] == "total_revenue"
    assert result["value"] == 12345.67
    assert result["date_from"] == "2026-01-01"
    assert result["date_to"] == "2026-01-31"


@patch("shopstream_mcp.tools.query_metrics.run_query")
def test_unknown_metric_raises(mock_run_query):
    with pytest.raises(ValueError, match="Unknown metric"):
        run("not_a_real_metric", "2026-01-01", "2026-01-31")
    mock_run_query.assert_not_called()
