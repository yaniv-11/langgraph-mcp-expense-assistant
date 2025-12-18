# Agentic Expense Assistant

A robust, asynchronous chatbot built with **LangGraph**, **Streamlit**, and **Groq (Llama 3.3)**. This agent integrates with a remote **Model Context Protocol (MCP)** server to manage expenses and supports persistent chat sessions.

## 🚀 Features

*   **⚡ Asynchronous Architecture**: Fully async event loop using `asyncio` and `LangGraph` for non-blocking performance.
*   **🛠️ MCP Integration**: Connects to a remote MCP server via SSE to dynamically load and execute tools (e.g., `add_expense`, `list_expenses`).
*   **🧠 Intelligent Routing**: Uses a custom router node to decide between performing a tool call or chatting normally, with fallback mechanisms.
*   **💾 Persistent Memory**: SQLite-based checkpointer (`AsyncSqliteSaver`) stores chat history across sessions.
*   **💬 Chat Interface**: Streamlit UI with a sidebar history manager to create new chats or switch between old ones.
*   **🛡️ Robust Error Handling**: Includes defensive prompting, schema validation fixes, and model parameter tuning for stability.

## 🛠️ Tech Stack

*   **Framework**: LangGraph, LangChain
*   **UI**: Streamlit
*   **LLM**: Groq (Llama-3.3-70b-versatile)
*   **Protocol**: Model Context Protocol (MCP)
*   **Database**: SQLite (via aiosqlite)

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/agentic-expense-assistant.git
    cd agentic-expense-assistant
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment**:
    Create a `.env` file:
    ```env
    GROQ_API_KEY=your_groq_api_key
    MCP_EXPENSES_BASE_URL=http://127.0.0.1:8000/sse
    ```

## 🏃‍♂️ Usage

1.  **Start the MCP Server**:
    Ensure your remote MCP server (expenses) is running at the configured URL.

2.  **Run the Chatbot**:
    ```bash
    streamlit run streamlit_app.py
    ```

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
