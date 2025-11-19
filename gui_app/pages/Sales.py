import streamlit as st
import pandas as pd
from utils.db import get_connection

st.title("🧾 Sales Entry")

# جميع الأدوار مسموح إلا viewer
if st.session_state.role == "viewer":
    st.error("Access denied.")
    st.stop()

conn = get_connection()
products = pd.read_sql("SELECT id, name FROM products", conn)

product = st.selectbox("Select Product:", products["name"])
qty = st.number_input("Quantity Sold:", min_value=1)

if st.button("Add Sale"):
    product_id = int(products[products["name"] == product]["id"].iloc[0])
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sales (product_id, quantity_sold) VALUES (%s, %s)",
        (product_id, qty)
    )
    conn.commit()
    st.success("Sale added successfully!")

conn.close()

