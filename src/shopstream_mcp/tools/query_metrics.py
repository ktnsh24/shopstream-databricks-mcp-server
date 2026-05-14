"""Tool: query_metrics — returns business KPIs from the Gold revenue table."""

from shopstream_mcp.db import run_query


def run(
    metric: str,
    date_from: str,
    date_to: str,
) -> dict:
    """
    Query a business metric from the Gold layer for a date range.

    Args:
        metric: One of 'total_revenue', 'order_count', 'avg_order_value',
                'return_rate', 'new_customers'.
        date_from: Start date (inclusive), format YYYY-MM-DD.
        date_to: End date (inclusive), format YYYY-MM-DD.

    Returns:
        Dict with the metric name, value, and date range.
    """
    allowed = {
        "total_revenue": "SUM(revenue)",
        "order_count": "COUNT(order_id)",
        "avg_order_value": "AVG(revenue)",
        "return_rate": "SUM(CASE WHEN is_returned THEN 1 ELSE 0 END) / COUNT(*)",
        "new_customers": "COUNT(DISTINCT customer_id)",
    }
    if metric not in allowed:
        raise ValueError(f"Unknown metric '{metric}'. Choose from: {list(allowed)}")

    expr = allowed[metric]
    sql = f"""
        SELECT {expr} AS value
        FROM helix_gold.sales.revenue_daily
        WHERE order_date BETWEEN '{date_from}' AND '{date_to}'
    """
    rows = run_query(sql)
    return {
        "metric": metric,
        "value": rows[0]["value"],
        "date_from": date_from,
        "date_to": date_to,
    }
