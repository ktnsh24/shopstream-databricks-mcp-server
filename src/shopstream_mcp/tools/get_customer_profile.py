"""Tool: get_customer_profile — returns enriched customer record from Silver dim."""

from shopstream_mcp.db import run_query


def run(customer_id: str) -> dict:
    """
    Return the full customer profile including lifetime value and segment.

    Args:
        customer_id: The customer's unique identifier.

    Returns:
        Dict with customer_id, name, email, segment, lifetime_value,
        total_orders, registration_date.

    Raises:
        ValueError: If customer_id is not found.
    """
    sql = f"""
        SELECT
            c.customer_id,
            c.full_name,
            c.email,
            c.segment,
            c.registration_date,
            COALESCE(SUM(o.revenue), 0) AS lifetime_value,
            COUNT(o.order_id) AS total_orders
        FROM helix_silver.customers.dim_customers_scd2 c
        LEFT JOIN helix_gold.sales.fct_orders o
            ON c.customer_id = o.customer_id
        WHERE c.customer_id = '{customer_id}'
          AND c.is_current = true
        GROUP BY
            c.customer_id, c.full_name, c.email, c.segment, c.registration_date
    """
    rows = run_query(sql)
    if not rows:
        raise ValueError(f"Customer '{customer_id}' not found.")
    return rows[0]
