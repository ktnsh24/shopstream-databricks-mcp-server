"""Tool: query_orders — returns recent orders with optional filters."""

from shopstream_mcp.db import run_query


def run(
    customer_id: str | None = None,
    status: str | None = None,
    limit: int = 20,
) -> list[dict]:
    """
    Return recent orders from the Gold layer.

    Args:
        customer_id: Optional — filter to orders for a specific customer.
        status: Optional — one of 'completed', 'pending', 'returned', 'cancelled'.
        limit: Max rows to return (default 20, max 100).

    Returns:
        List of order dicts with order_id, customer_id, status, revenue, order_date.
    """
    limit = min(limit, 100)
    filters = []
    if customer_id:
        filters.append(f"customer_id = '{customer_id}'")
    if status:
        filters.append(f"status = '{status}'")

    where = ("WHERE " + " AND ".join(filters)) if filters else ""
    sql = f"""
        SELECT order_id, customer_id, status, revenue, order_date
        FROM helix_gold.sales.fct_orders
        {where}
        ORDER BY order_date DESC
        LIMIT {limit}
    """
    return run_query(sql)
