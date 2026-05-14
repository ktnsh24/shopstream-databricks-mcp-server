"""Tool: search_products — full-text search over the product catalogue."""

from shopstream_mcp.db import run_query


def run(query: str, limit: int = 10) -> list[dict]:
    """
    Search for products by name or description using SQL ILIKE.

    Args:
        query: Search term (e.g. 'wireless headphones').
        limit: Max results to return (default 10, max 50).

    Returns:
        List of product dicts with product_id, name, category, price, stock_status.
    """
    limit = min(limit, 50)
    safe_query = query.replace("'", "''")  # basic SQL injection prevention
    sql = f"""
        SELECT product_id, name, category, price, stock_status
        FROM helix_silver.products.dim_products_scd1
        WHERE name ILIKE '%{safe_query}%'
           OR description ILIKE '%{safe_query}%'
        ORDER BY name
        LIMIT {limit}
    """
    return run_query(sql)
