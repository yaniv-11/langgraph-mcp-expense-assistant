from langgraph.graph import StateGraph, END
from state import ChatState
from langgraph.graph import StateGraph, END
from state import ChatState

from nodes.router import router_node
from nodes.chatbot import chatbot_node

from nodes.tool_executor import tool_executor_node

graph = StateGraph(ChatState)

graph.add_node("router", router_node)
graph.add_node("chatbot", chatbot_node)

graph.add_node("tool_executor", tool_executor_node)

graph.set_entry_point("router")

graph.add_conditional_edges(
    "router",
    lambda x: x["route"],
    {
        "NORMAL_CHAT": "chatbot",
        "TOOL_CALL": "tool_executor"
    }
)



graph.add_edge("tool_executor", "chatbot")
graph.add_edge("chatbot", END)

# Export the graph definition but don't compile with sync checkpointer
# chat_app will be compiled dynamically or we can compile a default one without checkpointer if needed
# but better to handle it in the app.

def get_graph():
    return graph
