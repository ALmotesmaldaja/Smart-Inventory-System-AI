import streamlit as st
from utils.auth import verify_user
from utils.db import get_connection
import time   # ← تمت الإضافة

st.set_page_config(page_title="Login", page_icon="🔐", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.title("🔐 Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    user = verify_user(username, password)

    if user:
        st.session_state.logged_in = True
        st.session_state.username = user["username"]
        st.session_state.role = user["role"]

        # 🕒 تسجيل وقت الدخول (للـ Auto Logout)
        st.session_state.login_time = time.time()

        # 🔥 تسجيل الدخول في سجل login_logs
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO login_logs (username, role) VALUES (%s, %s)",
            (user["username"], user["role"])
        )
        conn.commit()
        conn.close()

        st.success("Login successful!")
        st.switch_page("pages/Home.py")


    else:
        st.error("Invalid username or password")
