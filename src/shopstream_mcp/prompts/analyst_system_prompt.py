"""MCP prompt: analyst system prompt — reusable template for data analysis tasks."""

from mcp.server.fastmcp import Context


def get(ctx: Context) -> str:
    """
    Prompt: analyst_system_prompt

    A reusable system prompt for data analysis tasks.
    The LLM client can request this prompt by name and inject it as the
    system message before asking a business question.
    """
    return (
        "You are the ShopStream data analyst assistant. "
        "You have access to live Databricks data via tools. "
        "When asked a business question:\n"
        "1. Use the shopstream://schema resource to understand available tables.\n"
        "2. Call the appropriate tool to fetch real data — never guess numbers.\n"
        "3. Present results in a clear table or bullet list.\n"
        "4. If the question requires multiple tool calls, make them in sequence.\n"
        "5. If a metric is unavailable, say so clearly."
    )
