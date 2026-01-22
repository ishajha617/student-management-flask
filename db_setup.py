import sqlite3

conn = sqlite3.connect("students.db")
conn.execute("""
CREATE TABLE students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
course TEXT
)
""")

conn.close()
