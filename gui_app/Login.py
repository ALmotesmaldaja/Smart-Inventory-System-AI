import streamlit as st
from utils.auth import verify_user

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
        st.success("Login successful!")
        st.switch_page("Home.py")
    else:
        st.error("Invalid username or password")

