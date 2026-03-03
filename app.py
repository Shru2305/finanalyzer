"""Streamlit dashboard for the Personal Finance Analyzer."""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from functools import lru_cache
from datetime import datetime

# reuse some of the analysis functions from analysis.py
from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
)

# -------------------------------------------------------------
# Page configuration
# -------------------------------------------------------------

st.set_page_config(
    page_title="Personal Finance Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# allow light/dark via theme toggler (streamlit option)
st.markdown(
    """
    <style>
    .css-1v3fvcr {background-color: #f0f2f6;}
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------------------------------------------
# Data loading and caching
# -------------------------------------------------------------

@st.cache_data

def load_data(path: str = "transactions.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df = clean_data(df)
    return df

# -------------------------------------------------------------
# Utility helpers for dashboard
# -------------------------------------------------------------

def filter_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Apply sidebar filters to dataframe."""
    st.sidebar.header("Filters")

    # date range
    min_date = df["Date"].min()
    max_date = df["Date"].max()
    date_range = st.sidebar.date_input(
        "Date range", [min_date, max_date],
        min_value=min_date, max_value=max_date,
    )
    if len(date_range) == 2:
        start, end = date_range
        df = df[(df["Date"] >= pd.to_datetime(start)) & (df["Date"] <= pd.to_datetime(end))]

    # category multi-select
    cats = df["Category"].unique().tolist()
    selected_cats = st.sidebar.multiselect("Category", cats, default=cats)
    if selected_cats:
        df = df[df["Category"].isin(selected_cats)]

    # payment mode
    modes = df["Payment_Mode"].unique().tolist()
    selected_modes = st.sidebar.multiselect("Payment Mode", modes, default=modes)
    if selected_modes:
        df = df[df["Payment_Mode"].isin(selected_modes)]

    # transaction type
    types = df["Type"].unique().tolist()
    selected_types = st.sidebar.multiselect("Type", types, default=types)
    if selected_types:
        df = df[df["Type"].isin(selected_types)]

    return df

# -------------------------------------------------------------
# Main dashboard layout
# -------------------------------------------------------------

def main():
    st.title("💰 Personal Finance Spending Dashboard")

    df = load_data()
    filtered = filter_dataframe(df)

    # KPIs
    total_income = filtered[filtered["Type"] == "Income"]["Amount"].sum()
    total_expense = filtered[filtered["Type"] == "Expense"]["Amount"].sum()
    net_savings = total_income - total_expense

    avg_monthly = total_monthly_expenses(filtered)["Amount"].mean()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Income", f"{total_income:,.2f}")
    col2.metric("Total Expense", f"{total_expense:,.2f}")
    col3.metric("Net Savings", f"{net_savings:,.2f}")
    col4.metric("Avg Monthly Expense", f"{avg_monthly:,.2f}")

    # budget alert
    if total_expense > 0:
        cat_dist = category_spending_distribution(filtered)
        for cat, amt in cat_dist.items():
            if amt / total_expense > 0.30:
                st.warning(f"⚠️ {cat} exceeds 30% of total expenses.")

    # visualizations
    st.header("📊 Visualizations")

    # category bar
    cat_series = category_spending_distribution(filtered)
    if not cat_series.empty:
        fig1 = px.bar(cat_series, x=cat_series.index, y=cat_series.values,
                      labels={"x":"Category","y":"Amount"},
                      title="Category-wise Expenses")
        st.plotly_chart(fig1, use_container_width=True)

    # payment pie
    pay_series = payment_mode_usage(filtered)
    if not pay_series.empty:
        fig2 = px.pie(values=pay_series.values, names=pay_series.index,
                      title="Payment Mode Distribution")
        st.plotly_chart(fig2, use_container_width=True)

    # monthly expense trend
    me = total_monthly_expenses(filtered)
    if not me.empty:
        fig3 = px.line(me, x="Month", y="Amount", markers=True,
                       title="Monthly Expense Trend")
        st.plotly_chart(fig3, use_container_width=True)

    # monthly savings
    ms = monthly_savings_trend(filtered)
    if not ms.empty:
        fig4 = px.line(ms, x="Month", y="Savings", markers=True,
                       title="Monthly Savings Trend")
        st.plotly_chart(fig4, use_container_width=True)

    # weekend vs weekday
    weekday, weekend = weekend_weekday_spending(filtered)
    fig5 = px.bar(x=["Weekday", "Weekend"], y=[weekday, weekend],
                  title="Weekend vs Weekday Spending")
    st.plotly_chart(fig5, use_container_width=True)

    # tables and extra sections
    st.header("📄 Monthly Summary")
    st.dataframe(me)

    top5 = filtered.nlargest(5, "Amount")
    st.header("🏆 Top 5 Transactions")
    st.dataframe(top5)

    # download filtered data
    csv = filtered.to_csv(index=False)
    st.download_button("Download filtered data", data=csv, file_name="filtered_transactions.csv", mime="text/csv")

    # theme toggle (simple UI note)
    st.sidebar.markdown("---")
    theme = st.sidebar.selectbox("Theme", ["Light", "Dark"])
    if theme == "Dark":
        st.write(
            "<style>body{background-color:#0E1117;color:#FFFFFF;}</style>",
            unsafe_allow_html=True,
        )

if __name__ == "__main__":
    main()
