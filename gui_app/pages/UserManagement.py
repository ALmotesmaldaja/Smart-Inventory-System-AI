import streamlit as st
import hashlib
import random
import string
from utils.db import get_connection
from utils.auth import auto_logout

# Auto Logout
auto_logout(max_minutes=10)

# حماية دخول الصفحة
if "logged_in" not in st.session_state:
    st.switch_page("Login")

if st.session_state.role != "admin":
    st.error("Access denied.")
    st.stop()

st.title("👤 User Management")

conn = get_connection()
cursor = conn.cursor(dictionary=True)

# =========================================================
# 🔐 دالة توليد باسورد قوي تلقائي
# =========================================================
def generate_strong_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()-_=+?"
    return ''.join(random.choice(characters) for _ in range(length))


# =========================================================
# SECTION 1 – CREATE NEW USER
# =========================================================
st.header("Create New User")

new_username = st.text_input("Username")
new_password = st.text_input("Password (optional)", type="password")

# زر توليد باسورد قوي
if st.button("Generate Strong Password"):
    generated_pw = generate_strong_password()
    st.session_state["generated_pw"] = generated_pw
    st.success(f"Generated Password: {generated_pw}")

# عرض الباسورد المولّد
if "generated_pw" in st.session_state:
    st.info(f"Generated Password: {st.session_state['generated_pw']}")

new_role = st.selectbox("Role", ["admin", "viewer"])

if st.button("Create User"):
    final_password = new_password if new_password else st.session_state.get("generated_pw", None)

    if not new_username or not final_password:
        st.error("Please provide a username and password (or generate one).")
    else:
        hashed_pw = hashlib.sha256(final_password.encode()).hexdigest()
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
            (new_username, hashed_pw, new_role),
        )
        conn.commit()

        st.success(f"User created successfully! Password: {final_password}")
        st.info("⚠️ Save this password now — it will not be shown again.")

        # مسح الباسورد المولّد بعد الإنشاء
        if "generated_pw" in st.session_state:
            del st.session_state["generated_pw"]

        st.rerun()


# =========================================================
# SECTION 2 – EDIT EXISTING USER
# =========================================================
st.header("Edit Existing User")

cursor.execute("SELECT username FROM users")
user_list = [row["username"] for row in cursor.fetchall()]

selected_user = st.selectbox("Select user to edit", user_list)

new_role_edit = st.selectbox("New Role", ["admin", "viewer"])
new_pass_edit = st.text_input("New Password (optional)", type="password")

col1, col2 = st.columns(2)

# ---- Update User ----
with col1:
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
        st.rerun()

# ---- Reset Password ----
with col2:
    if st.button("Reset Password for This User"):
        new_random_pw = generate_strong_password()
        hashed_new = hashlib.sha256(new_random_pw.encode()).hexdigest()

        cursor.execute(
            "UPDATE users SET password_hash=%s WHERE username=%s",
            (hashed_new, selected_user),
        )
        conn.commit()

        st.success(f"New password for '{selected_user}': {new_random_pw}")
        st.info("⚠️ Save this password — it will not appear again.")
        st.rerun()
