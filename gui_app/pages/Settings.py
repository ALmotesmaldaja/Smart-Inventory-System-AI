import streamlit as st

st.title("⚙ Settings")

if st.session_state.role != "admin":
    st.error("Admins only.")
    st.stop()

st.subheader("User Information")
st.write(f"Username: {st.session_state.username}")
st.write(f"Role: {st.session_state.role}")

st.success("Settings module ready for extension.")

