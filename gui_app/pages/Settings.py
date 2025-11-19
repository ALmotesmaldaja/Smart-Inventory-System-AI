import streamlit as st
from utils.auth import auto_logout

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.title("⚙ Settings")

if st.session_state.role != "admin":
    st.error("Admins only.")
    st.stop()

st.subheader("User Information")
st.write(f"Username: {st.session_state.username}")
st.write(f"Role: {st.session_state.role}")

st.success("Settings module ready for extension.")
