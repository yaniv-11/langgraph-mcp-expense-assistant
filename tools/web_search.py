import requests
from langchain_core.tools import tool

@tool
def web_search(query: str) -> str:
    """Quick web search via DuckDuckGo."""
    r = requests.get(
        "https://api.duckduckgo.com/",
        params={"q": query, "format": "json"}
    ).json()
    return r.get("AbstractText", "No result found")
