import streamlit as st
import hashlib
from utils.db import get_connection
from utils.auth import auto_logout

auto_logout(max_minutes=10)

if "logged_in" not in st.session_state:
    st.switch_page("Login")

if st.session_state.role != "admin":
    st.error("Access denied.")
    st.stop()

st.title("👤 User Management")

conn = get_connection()
cursor = conn.cursor(dictionary=True)

# =============================
# SECTION 1 – CREATE NEW USER
# =============================

st.header("Create New User")

new_username = st.text_input("Username")
new_password = st.text_input("Password", type="password")
new_role = st.selectbox("Role", ["admin", "viewer"])

if st.button("Create User"):
    if new_username and new_password:
        hashed_pw = hashlib.sha256(new_password.encode()).hexdigest()
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
            (new_username, hashed_pw, new_role),
        )
        conn.commit()

        st.success("User created successfully!")
        st.rerun()  # 🔥 بدل experimental_rerun

# =============================
# SECTION 2 – EDIT EXISTING USER
# =============================

st.header("Edit Existing User")

cursor.execute("SELECT username FROM users")
user_list = [row["username"] for row in cursor.fetchall()]

selected_user = st.selectbox("Select user to edit", user_list)

new_role_edit = st.selectbox("New Role", ["admin", "viewer"])
new_pass_edit = st.text_input("New Password (optional)", type="password")

if st.button("Update User"):
    if new_pass_edit:
        hashed_pw = hashlib.sha256(new_pass_edit.encode()).hexdigest()
        cursor.execute(
            "UPDATE users SET role=%s, password_hash=%s WHERE username=%s",
            (new_role_edit, hashed_pw, selected_user),
        )
    else:
        cursor.execute(
            "UPDATE users SET role=%s WHERE username=%s",
            (new_role_edit, selected_user),
        )

    conn.commit()
    st.success("User updated!")
    st.rerun()  # 🔥 هنا الخطأ الثاني
