import streamlit as st
import pandas as pd
from utils.db import get_connection

st.title("📜 Login Logs")

# Admin فقط
if st.session_state.role != "admin":
    st.error("Access denied.")
    st.stop()

conn = get_connection()
logs = pd.read_sql("SELECT * FROM login_logs ORDER BY login_time DESC", conn)
conn.close()

st.dataframe(logs)

