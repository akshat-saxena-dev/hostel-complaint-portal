import sqlite3

conn = sqlite3.connect("hostel.db")


cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints(
    id INTEGER PRIMARY KEY,
    title TEXT,
    description TEXT,
    room TEXT,
    student TEXT,
    resolved INTEGER
)
""")

conn.commit()

conn.close()