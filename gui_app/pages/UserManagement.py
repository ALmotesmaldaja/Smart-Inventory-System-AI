import streamlit as st
import pandas as pd
import hashlib
from utils.db import get_connection

st.title("👥 User Management")

# Admin فقط
if st.session_state.role != "admin":
    st.error("Access denied.")
    st.stop()

# عرض المستخدمين
conn = get_connection()
users = pd.read_sql("SELECT id, username, role FROM users", conn)

st.subheader("Existing Users")
st.dataframe(users)

st.divider()

# إضافة مستخدم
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

# حذف مستخدم
st.subheader("🗑 Delete User")

user_to_delete = st.selectbox("Select user to delete", users["username"])

if st.button("Delete User"):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username=%s", (user_to_delete,))
    conn.commit()
    st.warning(f"User '{user_to_delete}' deleted.")
    st.experimental_rerun()
st.divider()
st.subheader("✏️ Edit User")

# اختيار مستخدم للتعديل
edit_user = st.selectbox("Select user to edit", users["username"])

# جلب بيانات المستخدم
row = users[users["username"] == edit_user].iloc[0]
current_role = row["role"]

new_role = st.selectbox("New role", ["admin", "manager", "cashier", "viewer"], index=["admin", "manager", "cashier", "viewer"].index(current_role))

new_password = st.text_input("New Password (optional)", type="password")

if st.button("Update User"):
    cursor = conn.cursor()

    # تحديث الدور
    cursor.execute(
        "UPDATE users SET role=%s WHERE username=%s",
        (new_role, edit_user)
    )

    # تحديث كلمة المرور (إذا المستخدم كتب واحدة)
    if new_password.strip() != "":
        hashed = hashlib.sha256(new_password.encode()).hexdigest()
        cursor.execute(
            "UPDATE users SET password_hash=%s WHERE username=%s",
            (hashed, edit_user)
        )

    conn.commit()
    st.success("User updated successfully!")
    st.experimental_rerun()

conn.close()
