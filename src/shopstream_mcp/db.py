"""Shared Databricks SQL client used by all MCP tools."""

import os
from databricks import sql as dbsql


def get_connection():
    """Return a Databricks SQL connection using environment variables."""
    return dbsql.connect(
        server_hostname=os.environ["DATABRICKS_HOST"],
        http_path=os.environ["DATABRICKS_HTTP_PATH"],
        access_token=os.environ["DATABRICKS_TOKEN"],
    )


def run_query(sql: str) -> list[dict]:
    """
    Execute a SQL query and return results as a list of dicts.

    Each dict is one row: {column_name: value, ...}.
    """
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql)
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            return [dict(zip(columns, row)) for row in rows]
