import streamlit as st
import subprocess

st.title("🔮 AI Forecast")

if st.session_state.role not in ["admin", "manager"]:
    st.error("Access denied.")
    st.stop()

st.write("Run AI prediction models and update forecast table.")

if st.button("Run Forecast Model"):
    subprocess.run(["python", "ai_model/predict_stock.py"])
    st.success("Forecast generated successfully!")

