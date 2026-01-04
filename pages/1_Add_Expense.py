import streamlit as st
from src.database import create_connection, create_expense
from src.gemini_client import get_emoji_for_description

if 'user_id' not in st.session_state or not st.session_state['user_id']:
    st.warning("Please login to continue.")
    st.stop()

st.subheader("Add Expense")
conn = create_connection("expenses.db")

amount = st.number_input("Amount", min_value=0.0, format="%.2f")
description = st.text_area("Description")
date = st.date_input("Date")

if st.button("Add Expense"):
    if description:
        user_id = st.session_state['user_id']
        try:
            emoji = get_emoji_for_description(description)
        except Exception as e:
            st.error(f"Error getting emoji: {e}")
            emoji = "💰"
        create_expense(conn, user_id, amount, description, str(date), emoji)
        st.success("Expense Added")
    else:
        st.warning("Description cannot be empty.")
