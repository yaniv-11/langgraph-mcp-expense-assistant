from llm_grok import GrokChatModel

llm = GrokChatModel()

from langchain_core.messages import SystemMessage
from datetime import datetime

def chatbot_node(state):
    date_str = datetime.now().strftime("%Y-%m-%d")
    system_prompt = SystemMessage(content=f"You are a helpful assistant. Today's date is {date_str}. Use the provided context/tools outputs to answer the user directly. Do not call any tools.")
    
    messages = [system_prompt] + state["messages"]
    response = llm.invoke(messages)
    return {"messages": state["messages"] + [response]}
