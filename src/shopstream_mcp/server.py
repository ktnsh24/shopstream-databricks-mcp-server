"""
ShopStream MCP Server — entry point.

Registers all tools, resources, and prompts with the MCP server instance.
Supports both stdio (local/Claude Desktop) and SSE (HTTP) transports.
"""

from mcp.server.fastmcp import FastMCP

from shopstream_mcp.tools import (
    query_metrics,
    query_orders,
    get_customer_profile,
    search_products,
    forecast_revenue,
    get_data_quality_report,
)
from shopstream_mcp.resources import (
    shopstream_schema,
    available_metrics,
)
from shopstream_mcp.prompts import (
    analyst_system_prompt,
    data_quality_prompt,
)

mcp = FastMCP(
    name="shopstream-databricks-mcp-server",
    instructions=(
        "You are the ShopStream data assistant. "
        "Use the available tools to query live Databricks data about orders, "
        "customers, products, and revenue. Always prefer tools over guessing."
    ),
)

# ── Tools (LLM can call these) ──────────────────────────────────────────────
mcp.tool()(query_metrics.run)
mcp.tool()(query_orders.run)
mcp.tool()(get_customer_profile.run)
mcp.tool()(search_products.run)
mcp.tool()(forecast_revenue.run)
mcp.tool()(get_data_quality_report.run)

# ── Resources (LLM can read these as context) ───────────────────────────────
mcp.resource("shopstream://schema")(shopstream_schema.read)
mcp.resource("shopstream://metrics/available")(available_metrics.read)

# ── Prompts (reusable prompt templates) ─────────────────────────────────────
mcp.prompt()(analyst_system_prompt.get)
mcp.prompt()(data_quality_prompt.get)
