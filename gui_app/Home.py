import streamlit as st
from utils.auth import auto_logout

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.set_page_config(page_title="Smart Inventory", page_icon="🛒", layout="wide")

st.title(f"🛒 Smart Inventory System")
st.subheader(f"Welcome, **{st.session_state.username}** 👋")

st.info("Use the left sidebar to navigate between system pages.")
