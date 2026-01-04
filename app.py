import streamlit as st
from src.database import create_connection, create_tables, create_user, get_user
from src.auth import hash_password, verify_password

st.title("Smart Expense Tracker")

conn = create_connection("expenses.db")
create_tables(conn)

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
    st.session_state['username'] = ''
    st.session_state['user_id'] = 0

if not st.session_state['logged_in']:
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        st.subheader("Login Section")
        username = st.text_input("User Name")
        password = st.text_input("Password", type='password')

        if st.button("Login"):
            user = get_user(conn, username)
            if user and verify_password(password, user[2]):
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.session_state['user_id'] = user[0]
                st.success(f"Logged in as {username}")
                st.rerun()
            else:
                st.warning("Incorrect Username/Password")

    with signup_tab:
        st.subheader("Create New Account")
        new_user = st.text_input("Username", key="new_username")
        new_password = st.text_input("Password", type='password', key="new_password")

        if st.button("Signup"):
            try:
                hashed_new_password = hash_password(new_password)
                user_id = create_user(conn, new_user, hashed_new_password)
                st.session_state['logged_in'] = True
                st.session_state['username'] = new_user
                st.session_state['user_id'] = user_id
                st.success(f"Account created for {new_user}")
                st.rerun()
            except ValueError as e:
                st.error(e)
else:
    st.write(f"Welcome {st.session_state['username']}")
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.session_state['username'] = ''
        st.session_state['user_id'] = 0
        st.rerun()

