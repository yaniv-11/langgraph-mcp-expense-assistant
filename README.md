🧠 Agentic Expense Assistant

An asynchronous, tool-aware AI assistant built using LangGraph, Streamlit, and Groq .
The assistant integrates with a remote Model Context Protocol (MCP) server to manage expenses and supports persistent, resumable chat sessions.

MCP repository:

https://github.com/yaniv-11/.MCP-Expense-Tracker

🎯 Project Overview

This project demonstrates how to build an agentic AI system where an LLM can:

Decide when to respond conversationally

Decide when to invoke external tools

Execute those tools through a remote MCP server

Maintain conversation state across sessions

The focus of this project is agent orchestration, tool routing, and persistent memory, rather than model training.

🧩 What the Assistant Does

Accepts natural language expense-related queries

Routes requests between:

normal chat responses

MCP tool execution (e.g., expense operations)

Executes tools exposed by a remote MCP server via SSE

Stores and restores chat history using SQLite

Allows users to switch between previous chat sessions from the UI

🏗️ Architecture (Implemented)
Streamlit UI
     ↓
LangGraph State Machine
     ↓
Router Node
  ├─ Chat Response
  └─ MCP Tool Call (SSE)
          ↓
   Remote MCP Server

🚀 Implemented Features

Asynchronous execution

Uses asyncio throughout the agent, tool calls, and memory layer

LangGraph-based agent

Explicit state machine with a router node

Conditional branching between chat and tool execution

MCP tool integration

Connects to a remote MCP server over Server-Sent Events (SSE)

Dynamically loads available tools

Executes tools such as adding or listing expenses

Persistent chat memory

Uses AsyncSqliteSaver

Stores messages per chat session

Supports resuming previous conversations

Streamlit chat interface

Chat-style UI

Sidebar for creating and switching chat sessions

Error handling

Handles malformed tool schemas

Fallback behavior when tool execution fails

🛠️ Tech Stack
Component	Technology
Agent Framework	LangGraph
LLM Orchestration	LangChain
UI	Streamlit
LLM	Groq (Llama-3.3-70B-Versatile)
Tool Protocol	Model Context Protocol (MCP)
Transport	Server-Sent Events (SSE)
Memory	SQLite (aiosqlite)
📦 Installation
git clone https://github.com/yaniv-11/langgraph-mcp-expense-assistant.git
cd langgraph-mcp-expense-assistant

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

🔐 Environment Configuration

Create a .env file:

GROQ_API_KEY=your_groq_api_key
MCP_EXPENSES_BASE_URL=http://127.0.0.1:8000/sse

▶️ Running the Application

Start the MCP expense server
The MCP server exposing expense-related tools must be running.

Run the Streamlit app

streamlit run streamlit_app.py

🤝 Contributing

Pull requests are welcome.
Please open an issue before making major changes.

🧑‍💻 Author

Yaniv
