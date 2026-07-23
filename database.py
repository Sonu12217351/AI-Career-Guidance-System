import sqlite3

conn = sqlite3.connect("career_guidance.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    email TEXT UNIQUE,
    phone TEXT,
    current_class TEXT,
    school TEXT,
    city TEXT,
    password TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")