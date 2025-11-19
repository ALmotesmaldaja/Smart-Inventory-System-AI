import streamlit as st
from utils.auth import auto_logout
import pandas as pd
from utils.db import get_connection

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.title("📊 Dashboard")

if st.session_state.role not in ["admin", "manager"]:
    st.error("Access denied.")
    st.stop()

conn = get_connection()
products = pd.read_sql("SELECT * FROM products", conn)
forecast = pd.read_sql("SELECT * FROM ai_forecast", conn)
sales = pd.read_sql("SELECT * FROM sales", conn)
conn.close()

st.subheader("Inventory")
st.dataframe(products)

st.subheader("Forecast")
st.dataframe(forecast)

st.subheader("Daily Sales Chart")
st.line_chart(sales["quantity_sold"])

