import streamlit as st

st.set_page_config(page_title="Smart Inventory", page_icon="🛒", layout="wide")

# حماية الصفحة
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("Login.py")

st.title(f"🛒 Smart Inventory System")
st.subheader(f"Welcome, **{st.session_state.username}** 👋")

st.info("Use the left sidebar to navigate between system pages.")

