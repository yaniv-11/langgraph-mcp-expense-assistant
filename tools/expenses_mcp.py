from config import MCP_EXPENSES_BASE_URL
from tools.mcp_client_utils import get_mcp_tools_sync

def get_expenses_tools():
    """
    Fetches tools from the expenses MCP server.
    """
    try:
        return get_mcp_tools_sync(MCP_EXPENSES_BASE_URL)
    except Exception as e:
        print(f"Error loading MCP tools from {MCP_EXPENSES_BASE_URL}: {e}")
        return []
