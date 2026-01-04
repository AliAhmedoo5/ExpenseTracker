import streamlit as st
import pandas as pd
from datetime import datetime
from src.database import create_connection, get_expenses_by_user

if 'logged_in' not in st.session_state or not st.session_state['logged_in']:
    st.warning("Please login to continue.")
else:
    st.title("Dashboard")
    st.write("Welcome to your dashboard!")

    conn = create_connection("expenses.db")
    user_id = st.session_state['user_id']
    expenses = get_expenses_by_user(conn, user_id)

    if expenses:
        df = pd.DataFrame(expenses, columns=['ID', 'User ID', 'Amount', 'Description', 'Date', 'Emoji'])
        df['Date'] = pd.to_datetime(df['Date'])
        
        current_month = datetime.now().month
        current_year = datetime.now().year
        
        monthly_expenses = df[(df['Date'].dt.month == current_month) & (df['Date'].dt.year == current_year)]
        total_monthly_expenses = monthly_expenses['Amount'].sum()
        
        st.subheader(f"Total Expenses for {datetime.now().strftime('%B %Y')}: ${total_monthly_expenses:.2f}")

        st.dataframe(df)

        st.subheader("Spending Trend")
        spending_trend = df.set_index('Date')['Amount']
        st.line_chart(spending_trend)

        st.subheader("Study Mode")
        study_mode = st.selectbox("Group by", ["Week", "Month"])

        if study_mode == "Week":
            df['Week'] = df['Date'].dt.isocalendar().week
            weekly_expenses = df.groupby('Week')['Amount'].sum()
            st.bar_chart(weekly_expenses)
        
        elif study_mode == "Month":
            df['Month'] = df['Date'].dt.month
            monthly_expenses_grouped = df.groupby('Month')['Amount'].sum()
            st.bar_chart(monthly_expenses_grouped)

    else:
        st.write("No expenses yet.")
