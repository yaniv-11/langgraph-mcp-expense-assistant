import sqlite3
import pandas as pd
from config import SQLITE_DB_PATH

try:
    conn = sqlite3.connect(SQLITE_DB_PATH)
    cursor = conn.cursor()
    
    # Get tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables:", tables)
    
    for table_name in tables:
        table = table_name[0]
        print(f"\nSchema for {table}:")
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        for col in columns:
            print(col)
            
        print(f"\nSample data from {table}:")
        df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 5", conn)
        print(df)
        
    conn.close()
except Exception as e:
    print(f"Error: {e}")
