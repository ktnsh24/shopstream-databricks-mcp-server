"""MCP prompt: data_quality_prompt — template for DQ investigation tasks."""

from mcp.server.fastmcp import Context


def get(ctx: Context, table_name: str = "") -> str:
    """
    Prompt: data_quality_prompt

    A reusable prompt for investigating data quality issues.

    Args:
        table_name: Optional table to focus on. If empty, covers all tables.
    """
    scope = f"for table `{table_name}`" if table_name else "across all monitored tables"
    return (
        f"Investigate data quality {scope}.\n"
        "1. Call get_data_quality_report to fetch the latest DQ results.\n"
        "2. Identify any checks with status = 'FAIL' or high failure_count.\n"
        "3. Summarise the issues in plain language.\n"
        "4. Suggest likely root causes based on the check names.\n"
        "5. Recommend remediation steps."
    )
