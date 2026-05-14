"""Resource: available_metrics — tells the LLM which metric names are valid."""


def read() -> str:
    """
    Resource: shopstream://metrics/available

    Returns the list of metrics supported by the query_metrics tool.
    """
    return """
# Available Metrics (query_metrics tool)

| Metric name         | Description                                  |
|---------------------|----------------------------------------------|
| total_revenue       | Sum of revenue for the date range            |
| order_count         | Number of orders placed                      |
| avg_order_value     | Average revenue per order                    |
| return_rate         | Fraction of orders that were returned        |
| new_customers       | Distinct customers who placed at least 1 order |
"""
