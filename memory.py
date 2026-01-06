# import sqlite3
#
# # Connect to (or create) memory.db
# conn = sqlite3.connect("memory.db")
#
# # Create a cursor
# cursor = conn.cursor()
#
# # Create memory table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS memory (
#     key TEXT PRIMARY KEY,
#     value TEXT
# )
# """)
#
# conn.commit()
# conn.close()
#
# print("memory.db created with memory table")

import sqlite3

def save_memory(key, value):
    conn = sqlite3.connect("memory.db")
    cursor = conn.cursor()
    cursor.execute("INSERT OR REPLACE INTO memory (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()

def get_memory(key):
    conn = sqlite3.connect("memory.db")
    cursor = conn.cursor()
    cursor.execute("SELECT value FROM memory WHERE key = ?", (key,))
    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]
    else:
        return None

if __name__ == "__main__":
    #save_memory("name", "Manisha")
    print(get_memory("name"))