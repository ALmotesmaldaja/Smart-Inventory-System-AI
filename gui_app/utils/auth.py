import hashlib
import time
import streamlit as st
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
    
    return None   # ← مهم جداً


def auto_logout(max_minutes=10):
    if "login_time" not in st.session_state:
        return

    now = time.time()
    diff_minutes = (now - st.session_state.login_time) / 60

    if diff_minutes > max_minutes:
        # حذف الجلسة
        for key in ["logged_in", "username", "role", "login_time"]:
            if key in st.session_state:
                del st.session_state[key]

        st.warning("Session expired. Please log in again.")
        st.switch_page("Login.py")

    return None
