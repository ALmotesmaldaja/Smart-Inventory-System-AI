import streamlit as st
from utils.auth import auto_logout
import pandas as pd
import hashlib
from utils.db import get_connection

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login.py")

st.title("👥 User Management")

if st.session_state.role != "admin":
    st.error("Access denied.")
    st.stop()

conn = get_connection()
users = pd.read_sql("SELECT id, username, role FROM users", conn)

st.subheader("Existing Users")
st.dataframe(users)

st.divider()

# Add user
st.subheader("➕ Add New User")
new_username = st.text_input("Username")
new_password = st.text_input("Password", type="password")
new_role = st.selectbox("Role", ["admin", "manager", "cashier", "viewer"])

if st.button("Create User"):
    hashed = hashlib.sha256(new_password.encode()).hexdigest()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
        (new_username, hashed, new_role)
    )
    conn.commit()
    st.success("User created successfully!")
    st.experimental_rerun()

st.divider()

# Edit user
st.subheader("✏️ Edit User")
edit_user = st.selectbox("Select user to edit", users["username"])
row = users[users["username"] == edit_user].iloc[0]
current_role = row["role"]

new_role_edit = st.selectbox("New Role", ["admin", "manager", "cashier", "viewer"], index=["admin","manager","cashier","viewer"].index(current_role))
new_pass_edit = st.text_input("New Password (optional)", type="password")

if st.button("Update User"):
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role=%s WHERE username=%s", (new_role_edit, edit_user))

    if new_pass_edit.strip() != "":
        hashed = hashlib.sha256(new_pass_edit.encode()).hexdigest()
        cursor.execute("UPDATE users SET password_hash=%s WHERE username=%s", (hashed, edit_user))

    conn.commit()
    st.success("User updated!")
    st.experimental_rerun()

st.divider()

# Delete user
st.subheader("🗑 Delete User")
delete_user = st.selectbox("User to delete", users["username"])

if st.button("Delete"):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username=%s", (delete_user,))
    conn.commit()
    st.warning("User deleted.")
    st.experimental_rerun()

conn.close()
