# shopstream-databricks-mcp-server

MCP (Model Context Protocol) server that exposes ShopStream's Databricks data tools to AI clients — Claude Desktop, VS Code Copilot, Cursor, or any MCP-compatible host.

## What this is

The MCP server sits between an AI client and Databricks. Instead of the AI guessing numbers, it calls a tool, which runs a real SQL query against the live Gold layer, and returns real data.

```text
Claude / Copilot
      │  (MCP protocol)
      ▼
shopstream-mcp-server
      │  (Databricks SQL connector)
      ▼
Databricks SQL Warehouse
      │
      ▼
Unity Catalog Gold tables
```

## Tools exposed

| Tool | What it does |
|---|---|
| `query_metrics` | KPIs (revenue, order count, return rate) for a date range |
| `query_orders` | Recent orders with optional customer/status filter |
| `get_customer_profile` | Full customer record + lifetime value |
| `search_products` | Product catalogue full-text search |
| `forecast_revenue` | ML revenue forecast for next N days |
| `get_data_quality_report` | Latest DQ check results from Lakehouse Monitoring |

## Setup

```bash
git clone <this-repo>
cd shopstream-databricks-mcp-server
cp .env.example .env
# fill in DATABRICKS_HOST, DATABRICKS_HTTP_PATH, DATABRICKS_TOKEN
pip install -e ".[dev]"
```

## Run locally (stdio transport — Claude Desktop)

```bash
shopstream-mcp
```

Add to Claude Desktop `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "shopstream": {
      "command": "shopstream-mcp",
      "env": {
        "DATABRICKS_HOST": "https://your-workspace.azuredatabricks.net",
        "DATABRICKS_HTTP_PATH": "/sql/1.0/warehouses/xxx",
        "DATABRICKS_TOKEN": "your-token"
      }
    }
  }
}
```

## Run tests

```bash
pytest --tb=short -q
```

## Phase guide

See `helix/personal/07-phase-mcp-server.md` for full step-by-step build instructions.
