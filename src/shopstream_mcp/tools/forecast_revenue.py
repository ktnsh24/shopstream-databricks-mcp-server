"""Tool: forecast_revenue — returns the ML-generated revenue forecast from Gold."""

from shopstream_mcp.db import run_query


def run(days_ahead: int = 7) -> list[dict]:
    """
    Return revenue forecast for the next N days from the Gold forecast table.

    Args:
        days_ahead: Number of days to forecast (1–30).

    Returns:
        List of dicts with forecast_date, predicted_revenue, lower_bound,
        upper_bound (95% confidence interval).
    """
    if not 1 <= days_ahead <= 30:
        raise ValueError("days_ahead must be between 1 and 30.")

    sql = f"""
        SELECT
            forecast_date,
            predicted_revenue,
            lower_bound,
            upper_bound
        FROM helix_gold.forecasts.revenue_forecast
        WHERE forecast_date >= CURRENT_DATE
          AND forecast_date < DATE_ADD(CURRENT_DATE, {days_ahead})
        ORDER BY forecast_date
    """
    return run_query(sql)
