import hashlib
from utils.db import get_connection

def verify_user(username, password):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        return None

    hashed = hashlib.sha256(password.encode()).hexdigest()
    if hashed == user["password_hash"]:
        return user  # return full user info

    return None

