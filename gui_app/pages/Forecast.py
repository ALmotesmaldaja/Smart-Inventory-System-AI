import streamlit as st
from utils.auth import auto_logout
import subprocess

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.title("🔮 AI Forecast")

if st.session_state.role not in ["admin", "manager"]:
    st.error("Access denied.")
    st.stop()

if st.button("Run Forecast Model"):
    subprocess.run(["python", "ai_model/predict_stock.py"])
    st.success("Forecast generated successfully!")
