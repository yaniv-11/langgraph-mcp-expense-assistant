from tools.calculator import calculator
from tools.web_search import web_search
from tools.expenses_mcp import get_expenses_tools

# Static tools
TOOLS = {
    "calculator": calculator,
    "web_search": web_search,
    "web.run": web_search, # Alias for hallucinations
}

# Load dynamic tools
# Note: This runs at import time. In a production app you might want to load lazily or on startup.
mcp_tools = get_expenses_tools()
for tool in mcp_tools:
    TOOLS[tool.name] = tool
TOOLS["get_expenses"] = TOOLS.get("list_expenses", TOOLS.get("filter_expenses"))

from langchain_core.messages import HumanMessage

async def tool_executor_node(state):
    tool = state["pending_tool"]
    tool_fn = TOOLS[tool["name"]]

    result = await tool_fn.ainvoke(tool["args"])
    
    # Wrap result in a message so the LLM can read it
    msg = HumanMessage(content=f"Tool Output: {result}")

    return {
        "messages": state["messages"] + [msg],
        "pending_tool": None
    }
