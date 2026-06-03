from db import get_connection
import bcrypt

conn = get_connection()

cursor = conn.cursor()

hashed_password = bcrypt.hashpw(
    "admin123".encode(),
    bcrypt.gensalt()
).decode()

cursor.execute("""
    INSERT INTO users
    (username, password, role)
    VALUES (?, ?, ?)
""", (
    "warden",
    hashed_password,
    "warden"
))

conn.commit()

conn.close()

print("Warden added successfully")