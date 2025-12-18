import sys
import os
import asyncio

# Ensure we can import from the root
sys.path.append(os.getcwd())

from tools.expenses_mcp import get_expenses_tools

def main():
    print("Testing MCP Connection...")
    tools = get_expenses_tools()
    print(f"Found {len(tools)} tools.")
    
    for t in tools:
        print(f"- {t.name}: {t.description}")
        
    if not tools:
        print("No tools found. Please check if the server is running at http://127.0.0.1:8000/sse")
        sys.exit(1)
        
    print("\nVerification successful: Tools loaded.")

if __name__ == "__main__":
    main()
