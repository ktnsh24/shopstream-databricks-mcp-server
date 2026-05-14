"""Tests for search_products tool — verifies SQL injection prevention."""

import pytest
from unittest.mock import patch
from shopstream_mcp.tools.search_products import run


@patch("shopstream_mcp.tools.search_products.run_query")
def test_returns_product_list(mock_run_query):
    mock_run_query.return_value = [
        {"product_id": "P001", "name": "Wireless Headphones",
         "category": "Electronics", "price": 89.99, "stock_status": "in_stock"}
    ]
    result = run("headphones", limit=5)
    assert len(result) == 1
    assert result[0]["product_id"] == "P001"


@patch("shopstream_mcp.tools.search_products.run_query")
def test_limit_capped_at_50(mock_run_query):
    mock_run_query.return_value = []
    run("anything", limit=999)
    sql = mock_run_query.call_args[0][0]
    assert "LIMIT 50" in sql


@patch("shopstream_mcp.tools.search_products.run_query")
def test_single_quote_escaped(mock_run_query):
    mock_run_query.return_value = []
    run("O'Brien shoes")
    sql = mock_run_query.call_args[0][0]
    assert "O''Brien" in sql  # single quote escaped
