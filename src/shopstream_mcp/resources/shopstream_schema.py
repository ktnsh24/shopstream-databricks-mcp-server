"""MCP resources — static context the LLM can read before calling tools."""


def read() -> str:
    """
    Resource: shopstream://schema

    Returns the Unity Catalog schema overview so the LLM understands
    what tables and columns are available before deciding which tool to call.
    """
    return """
# ShopStream Unity Catalog Schema

## helix_gold.sales.revenue_daily
Aggregated daily revenue. One row per day.
Columns: order_date (date), revenue (decimal), order_count (int), avg_order_value (decimal)

## helix_gold.sales.fct_orders
One row per order. The main fact table.
Columns: order_id (string), customer_id (string), product_id (string),
         status (string), revenue (decimal), order_date (date), is_returned (bool)

## helix_silver.customers.dim_customers_scd2
Customer dimension with SCD Type 2 history.
Columns: customer_id, full_name, email, segment, registration_date,
         effective_from, effective_to, is_current (bool)

## helix_silver.products.dim_products_scd1
Product catalogue. Overwrites on change (SCD Type 1).
Columns: product_id, name, description, category, price, stock_status

## helix_gold.forecasts.revenue_forecast
ML-generated revenue forecasts (7-day rolling window).
Columns: forecast_date, predicted_revenue, lower_bound, upper_bound

## helix_gold.monitoring.data_quality_results
Lakehouse Monitoring output — one row per DQ check per run.
Columns: table_name, check_name, status, failure_count, run_timestamp
"""
