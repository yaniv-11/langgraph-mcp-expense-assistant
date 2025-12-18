import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from graph import get_graph
from memory.sqlite import get_async_checkpointer, get_all_threads, get_thread_name
import asyncio

st.set_page_config(page_title="LangGraph Chatbot", layout="centered")
st.title("LangGraph Chatbot")

# Persistent thread
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "user-1"

if "messages" not in st.session_state:
    st.session_state.messages = []

import uuid

# Sidebar
with st.sidebar:
    st.title("Chats")
    if st.button("New Chat", type="primary"):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()

    st.divider()
    
    threads = get_all_threads()
    for thread in threads:
        label = get_thread_name(thread)
        if st.button(label, key=f"btn_{thread}", use_container_width=True):
            st.session_state.thread_id = thread
            st.session_state.messages = [] # Should verify loading history logic
            st.rerun()

    st.caption(f"Current Thread: {st.session_state.thread_id}")

# Sync UI with Graph State
# On rerun, if messages is empty, try to fetch from graph
if not st.session_state.messages:
    async def load_history():
        async with get_async_checkpointer() as checkpointer:
            graph = get_graph()
            app = graph.compile(checkpointer=checkpointer)
            config = {"configurable": {"thread_id": st.session_state.thread_id}}
            current_state = await app.aget_state(config)
            if current_state.values.get("messages"):
                st.session_state.messages = current_state.values["messages"]
    
    # We must run this if messages are empty to restore state
    asyncio.run(load_history())

# Display chat history
# Display chat history
from langchain_core.messages import AIMessage, HumanMessage

for msg in st.session_state.messages:
    if isinstance(msg, (HumanMessage, AIMessage)):
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        st.chat_message(role).write(msg.content)
    elif isinstance(msg, dict):
         st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Type a message")

if user_input:
    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    async def run_chat():
        async with get_async_checkpointer() as checkpointer:
            graph = get_graph()
            chat_app = graph.compile(checkpointer=checkpointer)
            
            return await chat_app.ainvoke(
                {
                    "messages": [HumanMessage(content=user_input)]
                },
                config={"configurable": {"thread_id": st.session_state.thread_id}}
            )
    
    result = asyncio.run(run_chat())

    reply = result["messages"][-1].content
    st.session_state.messages.append(
        AIMessage(content=reply)
    )

    st.chat_message("assistant").write(reply)


