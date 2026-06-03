from db import get_connection

conn = get_connection()

cursor = conn.cursor()

cursor.execute("""
INSERT INTO complaints
(title, description, room, student, resolved)
VALUES (?, ?, ?, ?, ?)
""", (
    "Fan not working",
    "Ceiling fan stopped",
    "101",
    "akshat",
    0
))

conn.commit()

conn.close()

print("Inserted")