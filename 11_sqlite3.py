"""SQLite3: lightweight relational database support.
Use case: storing application data locally.
Built into Python; no installation needed.
"""
import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT)")
cursor.execute("INSERT INTO tasks (title) VALUES (?)", ("Explore Python tools",))
connection.commit()
cursor.execute("SELECT id, title FROM tasks")
print("Tasks:", cursor.fetchall())
connection.close()
