import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Daily Expense Tracker", layout="wide")

st.title("Daily Expense Tracker")

# --- Session state for storing expenses ---
if "expenses" not in st.session_state:
    st.session_state["expenses"] = pd.DataFrame(columns=["Date", "Category", "Amount"])

# --- Input Form ---
with st.form("expense_form", clear_on_submit=True):
    expense_date = st.date_input("Select Date", date.today())
    category = st.selectbox("Category", ["Food", "Transport", "Bills", "Shopping", "Other"])
    amount = st.number_input("Amount (PKR)", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("➕ Add Expense")
    
    if submitted:
        new_expense = {"Date": expense_date, "Category": category, "Amount": amount}
        st.session_state["expenses"] = pd.concat(
            [st.session_state["expenses"], pd.DataFrame([new_expense])],
            ignore_index=True
        )
        st.success("Expense added successfully!")

# --- Show Data ---
if not st.session_state["expenses"].empty:
    st.subheader("Expense History")
    st.dataframe(st.session_state["expenses"], use_container_width=True)

    # Summary
    st.subheader("Summary")
    total = st.session_state["expenses"]["Amount"].sum()
    st.write(f"**Total Expenses:** Rs. {total:.2f}")

    # Category-wise chart
    st.subheader("Category-wise Expenses")
    st.bar_chart(st.session_state["expenses"].groupby("Category")["Amount"].sum())
else:
    st.info("No expenses added yet. Please add one using the form above.")
