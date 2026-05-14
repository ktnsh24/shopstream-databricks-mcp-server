"""Tool: get_data_quality_report — returns latest DQ metrics from monitoring table."""

from shopstream_mcp.db import run_query


def run(table_name: str | None = None) -> list[dict]:
    """
    Return the latest data quality report from Lakehouse Monitoring.

    Args:
        table_name: Optional — filter to a specific table (e.g. 'fct_orders').
                    If None, returns report for all monitored tables.

    Returns:
        List of dicts with table_name, check_name, status, failure_count,
        run_timestamp.
    """
    filter_clause = ""
    if table_name:
        safe_name = table_name.replace("'", "''")
        filter_clause = f"WHERE table_name = '{safe_name}'"

    sql = f"""
        SELECT
            table_name,
            check_name,
            status,
            failure_count,
            run_timestamp
        FROM helix_gold.monitoring.data_quality_results
        {filter_clause}
        ORDER BY run_timestamp DESC
        LIMIT 50
    """
    return run_query(sql)
