import streamlit as st
from utils.auth import auto_logout
import pandas as pd
from utils.db import get_connection

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.title("🧾 Sales Entry")

if st.session_state.role == "viewer":
    st.error("Access denied.")
    st.stop()

conn = get_connection()
products = pd.read_sql("SELECT product_id, name FROM products", conn)


product = st.selectbox("Select Product:", products["name"])
qty = st.number_input("Quantity Sold:", min_value=1)

if st.button("Add Sale"):
    product_id = int(products[products["name"] == product]["product_id"].iloc[0])

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sales (product_id, quantity_sold) VALUES (%s, %s)",
        (product_id, qty)
    )
    conn.commit()
    st.success("Sale added successfully!")

conn.close()
