import json
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from llm_grok import GrokChatModel

llm = GrokChatModel()

SYSTEM_PROMPT_TEMPLATE = """
You are a router and tool caller.
Decide if the user's request requires a tool.

Available Tools:
1. calculator(expression: str) - Evaluate math.
2. web_search(query: str) - Search the web.
3. add_expense(amount: float, category: str, date: str, note: str) - Log an expense.
4. list_expenses(start_date: str, end_date: str) - List expenses (format YYYY-MM-DD).

Today's Date: {date}
First Day of Month: {start_of_month}

Output JSON ONLY:
{{
    "tool": "tool_name_or_null",
    "args": {{ ... args if tool ... }},
    "b_normal_chat": boolean
}}

If no tool is needed, set "tool": null and "b_normal_chat": true.
IMPORTANT: Do NOT use native tool calling. Do NOT generate tool_calls. Output purely raw JSON text.
"""

from datetime import datetime

def router_node(state):
    last_user = state["messages"][-1].content
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    start_of_month = now.replace(day=1).strftime("%Y-%m-%d")
    
    prompt = SYSTEM_PROMPT_TEMPLATE.format(date=date_str, start_of_month=start_of_month)

    decision = llm.invoke([
        SystemMessage(content=prompt),
        HumanMessage(content=last_user)
    ])

    content = decision.content.strip()
    # Cleanup markdown code blocks if present
    if content.startswith("```"):
        content = content.replace("```json", "").replace("```", "")
    
    try:
        data = json.loads(content)
    except:
        # Fallback to chat
        return {"route": "NORMAL_CHAT"}

    if data.get("tool"):
        return {
            "route": "TOOL_CALL",
            "pending_tool": {
                "name": data["tool"],
                "args": data["args"]
            }
        }
    else:
        return {"route": "NORMAL_CHAT"}
