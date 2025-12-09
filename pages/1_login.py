import streamlit as st
from auth import AuthManager

auth = AuthManager()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.title("🔐 Secure Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    success, role = auth.login(username, password)
    if success:
        st.session_state.logged_in = True
        st.session_state.role = role
        st.success(f"Logged in as {role}")
    else:
        st.error("Invalid login credentials.")
