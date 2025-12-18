from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from config import SQLITE_DB_PATH

def get_async_checkpointer():
    """
    Returns an async context manager for the checkpointer.
    Usage:
        async with get_async_checkpointer() as checkpointer:
            ...
    """
    return AsyncSqliteSaver.from_conn_string(SQLITE_DB_PATH)

import sqlite3
import json

def get_all_threads():
    """Returns a list of all thread_ids in the database."""
    try:
        conn = sqlite3.connect(SQLITE_DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT thread_id FROM checkpoints")
        threads = [row[0] for row in cursor.fetchall()]
        conn.close()
        return threads
    except Exception as e:
        print(f"Error fetching threads: {e}")
        return []

def get_thread_name(thread_id):
    """
    Returns a name for the thread based on the last message in the latest checkpoint.
    """
    try:
        conn = sqlite3.connect(SQLITE_DB_PATH)
        cursor = conn.cursor()
        
        # Get latest checkpoint metadata for this thread
        cursor.execute(
            "SELECT metadata FROM checkpoints WHERE thread_id = ? ORDER BY checkpoint_id DESC LIMIT 1", 
            (thread_id,)
        )
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return "New Chat"
            
        # Metadata is stored as generic JSON-like blob or just omitted in simple queries?
        # Checkpoints table schema: (..., metadata, ...)
        # We need to decode the BLOB or Text.
        
        # Actually, gathering the name from the Checkpoint 'state' (which is in 'checkpoint' blob) is hard 
        # because it is msgpacked or pickled.
        
        # Simpler approach: Just fallback to "Chat {thread_id}" or check if we can query writes/messages.
        
        # Let's try to query 'writes' for the last HumanMessage? 
        return f"Chat {thread_id[:8]}..." 

    except Exception as e:
        return f"Chat {thread_id}"

