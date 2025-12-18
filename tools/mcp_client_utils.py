from typing import List
from langchain_core.tools import StructuredTool
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import nest_asyncio

# Apply nested asyncio patch to allow running in environments with existing loops
nest_asyncio.apply()

async def fetch_mcp_tools(url: str) -> List[StructuredTool]:
    """
    Connects to an MCP server via SSE using MultiServerMCPClient, 
    fetches available tools, and returns them as LangChain StructuredTools.
    """
    servers = {
        "expense": {
            "transport": "sse",
            "url": url,
        }
    }

    client = MultiServerMCPClient(servers)
    
    # Initialize connection and get tools
    # MultiServerMCPClient manages the session internally
    tools = await client.get_tools()
    
    return tools

def get_mcp_tools_sync(url: str) -> List[StructuredTool]:
    """
    Synchronous wrapper for fetch_mcp_tools.
    """
    try:
        # Check if there is an existing loop
        loop = asyncio.get_event_loop()
        if loop.is_running():
            # If we are in a running loop (e.g. jupyter or streamlit context),
            # we can't use run_until_complete easily without nest_asyncio
            # but we applied it above.
            return loop.run_until_complete(fetch_mcp_tools(url))
        else:
            return asyncio.run(fetch_mcp_tools(url))
    except RuntimeError:
        # Fallback if get_event_loop fails
        return asyncio.run(fetch_mcp_tools(url))
