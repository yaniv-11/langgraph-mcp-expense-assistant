from tools.expenses_mcp import get_expenses_tools

tools = get_expenses_tools()
for tool in tools:
    if tool.name == "list_expenses":
        print(f"Tool: {tool.name}")
        print(f"Args: {tool.args}")
