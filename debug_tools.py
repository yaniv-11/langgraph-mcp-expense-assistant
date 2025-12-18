import asyncio
from tools.expenses_mcp import get_expenses_tools

async def main():
    tools = get_expenses_tools()
    print(f"Found {len(tools)} tools")
    for tool in tools:
        print(f"Tool Name: '{tool.name}'")

if __name__ == "__main__":
    # get_expenses_tools is sync wrapper? Let's check the file content again.
    # expenses_mcp.py uses get_mcp_tools_sync which presumably handles the loop or is sync.
    # Wait, previous refactor made things async?
    # Let's just try running it based on expenses_mcp.py signature.
    tools = get_expenses_tools()
    print(f"Found {len(tools)} tools")
    for tool in tools:
        print(f"Tool Name: '{tool.name}'")
