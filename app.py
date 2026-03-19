"""
Streamlit Interactive Dashboard for the Personal Finance Analyzer.

Features:
- Upload or load transaction data
- View transaction history
- Interactive visualizations
- Budget analysis
- Key metrics display
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Import analysis functions
from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
    total_income_expense_savings,
    top_expense_transactions,
)


# =====================================================================
# PAGE CONFIGURATION
# =====================================================================

st.set_page_config(
    page_title="Finanalyzer - Personal Finance Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 5px;
        padding: 20px;
        margin: 10px 0;
    }
    .header {
        color: #1f77b4;
        font-size: 2.5em;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)


# =====================================================================
# DATA LOADING
# =====================================================================

@st.cache_data
def load_data(filepath: str = "transactions.csv") -> pd.DataFrame:
    """Load and clean transaction data."""
    if not os.path.exists(filepath):
        st.error(f"❌ File not found: {filepath}")
        return None
    
    try:
        df = pd.read_csv(filepath)
        df = clean_data(df)
        return df
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return None


@st.cache_data
def load_uploaded_file(uploaded_file) -> pd.DataFrame:
    """Load uploaded CSV file."""
    try:
        df = pd.read_csv(uploaded_file)
        df = clean_data(df)
        return df
    except Exception as e:
        st.error(f"❌ Error loading uploaded file: {e}")
        return None


# =====================================================================
# SIDEBAR NAVIGATION
# =====================================================================

st.sidebar.markdown("# 💼 Finanalyzer")
st.sidebar.markdown("---")

# Data source selector
data_source = st.sidebar.radio(
    "📊 Data Source",
    options=["Load Default Data", "Upload CSV"],
    index=0
)

df = None

if data_source == "Load Default Data":
    if st.sidebar.button("📂 Load transactions.csv"):
        df = load_data("transactions.csv")
        if df is not None:
            st.sidebar.success(f"✅ Loaded {len(df)} transactions")
else:
    uploaded_file = st.sidebar.file_uploader(
        "📤 Upload CSV file",
        type=["csv"],
        help="Upload a CSV with columns: Date, Category, Amount, Type, Payment_Mode"
    )
    if uploaded_file is not None:
        df = load_uploaded_file(uploaded_file)
        if df is not None:
            st.sidebar.success(f"✅ Loaded {len(df)} transactions")

# Navigation menu
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "📑 Navigation",
    options=[
        "📊 Dashboard",
        "📈 Analytics",
        "💰 Budget Analysis",
        "📋 Transactions",
        "ℹ️ About"
    ]
)

# =====================================================================
# MAIN CONTENT AREA
# =====================================================================

if df is None:
    st.warning("⚠️ Please load data using the sidebar to get started")
    st.info("""
    **Getting Started:**
    1. Use the sidebar to load data
    2. Select a view from the navigation menu
    3. Explore your financial data
    """)
else:
    # =====================================================================
    # PAGE: DASHBOARD
    # =====================================================================
    if page == "📊 Dashboard":
        st.markdown("# 💼 Financial Dashboard")
        st.markdown("---")
        
        # Key Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        total_income, total_expense, total_savings = total_income_expense_savings(df)
        num_transactions = len(df)
        savings_rate = (total_savings / total_income * 100) if total_income > 0 else 0
        
        with col1:
            st.metric(
                label="💵 Total Income",
                value=f"${total_income:,.2f}",
                delta=None,
            )
        
        with col2:
            st.metric(
                label="💸 Total Expenses",
                value=f"${total_expense:,.2f}",
                delta=None,
            )
        
        with col3:
            st.metric(
                label="💰 Total Savings",
                value=f"${total_savings:,.2f}",
                delta=f"{savings_rate:.1f}%",
            )
        
        with col4:
            st.metric(
                label="📊 Transactions",
                value=num_transactions,
            )
        
        st.markdown("---")
        
        # Main visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Expenses by Category")
            category_dist = category_spending_distribution(df)
            fig_category = px.bar(
                x=category_dist.index,
                y=category_dist.values,
                labels={"x": "Category", "y": "Amount ($)"},
                title="Category-wise Expenses",
                color=category_dist.values,
                color_continuous_scale="Viridis",
            )
            fig_category.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig_category, use_container_width=True)
        
        with col2:
            st.subheader("💳 Payment Mode Distribution")
            payment_modes = payment_mode_usage(df)
            fig_payment = px.pie(
                values=payment_modes.values,
                names=payment_modes.index,
                title="Payment Mode Usage",
            )
            fig_payment.update_layout(height=400)
            st.plotly_chart(fig_payment, use_container_width=True)
        
        st.markdown("---")
        
        # Monthly trends
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Monthly Expenses Trend")
            monthly_exp = total_monthly_expenses(df)
            fig_monthly = px.line(
                monthly_exp,
                x="Month",
                y="Amount",
                title="Monthly Expenses Over Time",
                markers=True,
            )
            fig_monthly.update_layout(height=400)
            st.plotly_chart(fig_monthly, use_container_width=True)
        
        with col2:
            st.subheader("💚 Monthly Savings Trend")
            savings_trend = monthly_savings_trend(df)
            fig_savings = px.bar(
                savings_trend,
                x="Month",
                y="Savings",
                title="Monthly Savings",
                color="Savings",
                color_continuous_scale="RdYlGn",
            )
            fig_savings.update_layout(height=400)
            st.plotly_chart(fig_savings, use_container_width=True)
    
    # =====================================================================
    # PAGE: ANALYTICS
    # =====================================================================
    elif page == "📈 Analytics":
        st.markdown("# 📈 Detailed Analytics")
        st.markdown("---")
        
        # Top expenses
        st.subheader("🔝 Top 10 Highest Expenses")
        top_expenses = top_expense_transactions(df, top_n=10)
        if len(top_expenses) > 0:
            st.dataframe(
                top_expenses.style.format({"Amount": "${:.2f}"}),
                use_container_width=True,
                height=400
            )
        else:
            st.info("No expense transactions found")
        
        st.markdown("---")
        
        # Category breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Category Breakdown")
            category_breakdown = category_spending_distribution(df)
            st.dataframe(
                category_breakdown.reset_index().rename(
                    columns={"index": "Category", 0: "Amount"}
                ).style.format({"Amount": "${:.2f}"}),
                use_container_width=True
            )
        
        with col2:
            st.subheader("📅 Weekday vs Weekend")
            weekday, weekend = weekend_weekday_spending(df)
            fig_weekday = px.bar(
                x=["Weekday", "Weekend"],
                y=[weekday, weekend],
                labels={"x": "Day Type", "y": "Amount ($)"},
                title="Spending Comparison",
            )
            st.plotly_chart(fig_weekday, use_container_width=True)
    
    # =====================================================================
    # PAGE: BUDGET ANALYSIS
    # =====================================================================
    elif page == "💰 Budget Analysis":
        st.markdown("# 💰 Budget Analysis & Recommendations")
        st.markdown("---")
        
        total_income, total_expense, total_savings = total_income_expense_savings(df)
        
        # Budget overview
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"### 💵 Total Income\n**${total_income:,.2f}**")
        with col2:
            st.markdown(f"### 💸 Total Expenses\n**${total_expense:,.2f}**")
        with col3:
            savings_rate = (total_savings / total_income * 100) if total_income > 0 else 0
            st.markdown(f"### 📊 Savings Rate\n**{savings_rate:.1f}%**")
        
        st.markdown("---")
        
        # Category spending as percentage
        st.subheader("📊 Spending by Category (%)")
        category_dist = category_spending_distribution(df)
        category_pct = (category_dist / total_expense * 100).round(1)
        
        fig_pct = px.bar(
            x=category_pct.index,
            y=category_pct.values,
            labels={"x": "Category", "y": "Percentage (%)"},
            title="Category as % of Total Expenses",
            text=category_pct.values,
        )
        fig_pct.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        st.plotly_chart(fig_pct, use_container_width=True)
        
        st.markdown("---")
        
        # Recommendations
        st.subheader("💡 Budget Recommendations")
        
        threshold = st.slider("Set overspending threshold (%)", 0, 100, 30)
        
        found_issues = False
        for cat, amt in category_dist.items():
            pct = (amt / total_expense) * 100
            if pct > threshold:
                found_issues = True
                st.warning(f"⚠️ **{cat}**: {pct:.1f}% of expenses (${amt:,.2f})")
                st.write(f"→ Consider reducing spending in '{cat}'")
        
        if not found_issues:
            st.success(f"✅ All categories are within {threshold}% threshold!")
    
    # =====================================================================
    # PAGE: TRANSACTIONS
    # =====================================================================
    elif page == "📋 Transactions":
        st.markdown("# 📋 Transaction History")
        st.markdown("---")
        
        # Filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            transaction_type = st.multiselect(
                "Transaction Type",
                options=df["Type"].unique(),
                default=df["Type"].unique()
            )
        
        with col2:
            categories = st.multiselect(
                "Categories",
                options=sorted(df["Category"].unique()),
                default=sorted(df["Category"].unique())
            )
        
        with col3:
            min_amount = st.number_input("Min Amount ($)", value=0)
        
        # Apply filters
        filtered_df = df[
            (df["Type"].isin(transaction_type)) &
            (df["Category"].isin(categories)) &
            (df["Amount"] >= min_amount)
        ].copy()
        
        st.subheader(f"Showing {len(filtered_df)} of {len(df)} transactions")
        
        # Display table
        st.dataframe(
            filtered_df.sort_values("Date", ascending=False).style.format({
                "Amount": "${:.2f}",
                "Date": lambda x: x.strftime("%Y-%m-%d") if hasattr(x, 'strftime') else x
            }),
            use_container_width=True,
            height=600
        )
        
        # Download option
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data",
            data=csv,
            file_name="transactions_filtered.csv",
            mime="text/csv",
        )
    
    # =====================================================================
    # PAGE: ABOUT
    # =====================================================================
    elif page == "ℹ️ About":
        st.markdown("# ℹ️ About Finanalyzer")
        
        st.markdown("""
        ## 💼 Personal Finance Analyzer
        
        **Finanalyzer** is a comprehensive personal finance analysis tool that helps you understand 
        your spending patterns and make informed financial decisions.
        
        ### 🎯 Features
        - 📊 **Dashboard**: Quick overview of your financial health
        - 📈 **Analytics**: Detailed breakdown of spending patterns
        - 💰 **Budget Analysis**: Track spending by category and get recommendations
        - 📋 **Transaction History**: View and filter all transactions
        - 📥 **Data Export**: Download filtered data for further analysis
        
        ### 📈 Visualizations
        - Category-wise expense breakdown
        - Monthly trends and patterns
        - Payment mode distribution
        - Savings trends over time
        - Weekday vs weekend spending comparison
        
        ### 🚀 Getting Started
        1. Load your transaction data (CSV format)
        2. Review the dashboard for quick insights
        3. Explore detailed analytics
        4. Track your budget and savings goals
        
        ### 📝 Data Format
        Your CSV file should contain these columns:
        - **Date**: Transaction date (YYYY-MM-DD)
        - **Category**: Spending category
        - **Amount**: Transaction amount
        - **Type**: Transaction type (Expense/Income)
        - **Payment_Mode**: Payment method used
        - **Transaction_ID**: Unique identifier (optional)
        
        ### 💡 Tips
        - Use consistent category names
        - Include both income and expenses
        - Regular data updates for accurate insights
        - Export reports for record keeping
        
        ### 🔒 Privacy
        All data processing happens locally. Your data is never stored or transmitted.
        
        ---
        
        **Version**: 1.0.0  
        **Built with**: Streamlit, Pandas, Plotly  
        **License**: MIT
        """)
        
        st.markdown("---")
        st.markdown("Made with ❤️ for better financial awareness")


# =====================================================================
# FOOTER
# =====================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("""
**Finanalyzer v1.0.0**  
Personal Finance Analyzer

💡 Tips:
- Start with Dashboard for overview
- Use Analytics for deep dive
- Check Budget for recommendations
""")
