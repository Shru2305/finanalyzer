"""Analysis module containing functions for cleaning, examining and visualizing transaction data."""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple
import os

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["font.size"] = 10

# Ensure plots directory exists
PLOT_DIR = "plots"
os.makedirs(PLOT_DIR, exist_ok=True)


# =====================================================================
# DATA CLEANING & VALIDATION
# =====================================================================

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform comprehensive cleaning of the transactions dataframe.

    Operations:
    - Convert Date column to datetime
    - Ensure Amount is numeric
    - Drop or impute missing values
    - Remove duplicate transactions
    - Handle invalid dates

    Parameters
    ----------
    df : pd.DataFrame
        Raw transactions dataframe

    Returns
    -------
    pd.DataFrame
        Cleaned transactions dataframe
    """
    df = df.copy()

    # Convert date to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Convert amount to numeric
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # Drop rows with critical missing data
    initial_rows = len(df)
    df = df.dropna(subset=["Date", "Amount", "Category", "Type"])
    
    # Remove duplicates (keep first occurrence)
    df = df.drop_duplicates(subset=["Transaction_ID"], keep="first")
    
    print(f"✓ Cleaned data: {initial_rows} → {len(df)} rows")

    return df


# =====================================================================
# EXPLORATORY DATA ANALYSIS FUNCTIONS
# =====================================================================

def total_monthly_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total expenses per month.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe

    Returns
    -------
    pd.DataFrame
        DataFrame with columns [Month, Amount]
    """
    expenses = df[df["Type"] == "Expense"].copy()
    expenses["Month"] = expenses["Date"].dt.to_period("M")
    summary = expenses.groupby("Month")["Amount"].sum().reset_index()
    summary.columns = ["Month", "Amount"]
    summary["Month"] = summary["Month"].dt.to_timestamp()
    return summary


def category_spending_distribution(df: pd.DataFrame) -> pd.Series:
    """
    Calculate total spending per category (expenses only).

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe

    Returns
    -------
    pd.Series
        Spending per category, sorted descending
    """
    expenses = df[df["Type"] == "Expense"]
    return expenses.groupby("Category")["Amount"].sum().sort_values(ascending=False)


def payment_mode_usage(df: pd.DataFrame) -> pd.Series:
    """
    Calculate usage percentage of each payment mode across all transactions.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe

    Returns
    -------
    pd.Series
        Payment mode distribution as percentages
    """
    return df["Payment_Mode"].value_counts(normalize=True) * 100


def monthly_savings_trend(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate monthly savings (income - expense).

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe

    Returns
    -------
    pd.DataFrame
        DataFrame with columns [Month, Savings]
    """
    df_copy = df.copy()
    df_copy["Month"] = df_copy["Date"].dt.to_period("M")
    pivot = df_copy.pivot_table(
        index="Month", columns="Type", values="Amount", aggfunc="sum", fill_value=0
    )
    pivot["Savings"] = pivot.get("Income", 0) - pivot.get("Expense", 0)
    result = pivot[["Savings"]].reset_index()
    result["Month"] = result["Month"].dt.to_timestamp()
    return result


def total_income_expense_savings(df: pd.DataFrame, fixed_monthly_income: float = 0) -> Tuple[float, float, float]:
    """
    Calculate total income, expenses, and savings.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe
    fixed_monthly_income : float
        Optional fixed monthly income (if not in data)

    Returns
    -------
    Tuple[float, float, float]
        (total_income, total_expense, total_savings)
    """
    total_income = df[df["Type"] == "Income"]["Amount"].sum() if "Income" in df["Type"].values else 0
    total_expense = df[df["Type"] == "Expense"]["Amount"].sum() if "Expense" in df["Type"].values else 0
    total_savings = total_income - total_expense
    
    return total_income, total_expense, total_savings


def weekend_weekday_spending(df: pd.DataFrame) -> Tuple[float, float]:
    """
    Compare spending between weekdays and weekends.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe

    Returns
    -------
    Tuple[float, float]
        (weekday_spend, weekend_spend)
    """
    expenses = df[df["Type"] == "Expense"].copy()
    expenses["Weekday"] = expenses["Date"].dt.weekday
    weekday = expenses[expenses["Weekday"] < 5]["Amount"].sum()
    weekend = expenses[expenses["Weekday"] >= 5]["Amount"].sum()
    return weekday, weekend


def top_expense_transactions(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """
    Get the top N highest expense transactions.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe
    top_n : int
        Number of top transactions to return

    Returns
    -------
    pd.DataFrame
        Top N expenses sorted by amount
    """
    expenses = df[df["Type"] == "Expense"].copy()
    return expenses.nlargest(top_n, "Amount")[["Date", "Category", "Amount", "Payment_Mode"]]


# =====================================================================
# VISUALIZATION FUNCTIONS
# =====================================================================

def _save_and_close(fig, name: str) -> None:
    """Helper function to save and close matplotlib figures."""
    path = os.path.join(PLOT_DIR, name)
    fig.savefig(path, bbox_inches="tight", dpi=300)
    plt.close(fig)
    print(f"  📊 Plot saved: {name}")


def plot_category_expenses(category_series: pd.Series) -> None:
    """
    Create bar chart of expenses by category.

    Parameters
    ----------
    category_series : pd.Series
        Category-wise expense amounts
    """
    fig = plt.figure(figsize=(10, 6))
    colors = sns.color_palette("husl", len(category_series))
    sns.barplot(x=category_series.index, y=category_series.values, palette=colors)
    plt.title("Category-wise Expenses", fontsize=16, fontweight="bold")
    plt.xlabel("Category", fontsize=12)
    plt.ylabel("Total Amount ($)", fontsize=12)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    _save_and_close(fig, "category_expenses.png")


def plot_monthly_expenses(monthly_df: pd.DataFrame) -> None:
    """
    Create line chart of monthly expense trends.

    Parameters
    ----------
    monthly_df : pd.DataFrame
        Monthly expense data with columns [Month, Amount]
    """
    fig = plt.figure(figsize=(12, 6))
    plt.plot(monthly_df["Month"], monthly_df["Amount"], marker="o", linestyle="-", 
             color="#2E86AB", linewidth=2.5, markersize=6)
    plt.title("Monthly Expense Trend", fontsize=16, fontweight="bold")
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("Total Expenses ($)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    _save_and_close(fig, "monthly_expenses.png")


def plot_payment_mode_distribution(payment_series: pd.Series) -> None:
    """
    Create pie chart of payment mode distribution.

    Parameters
    ----------
    payment_series : pd.Series
        Payment mode usage percentages
    """
    fig = plt.figure(figsize=(9, 6))
    colors = sns.color_palette("Set2")
    plt.pie(payment_series.values, labels=payment_series.index, autopct="%1.1f%%", 
            startangle=140, colors=colors, explode=[0.05]*len(payment_series))
    plt.title("Payment Mode Distribution", fontsize=16, fontweight="bold")
    plt.axis("equal")
    plt.tight_layout()
    _save_and_close(fig, "payment_mode_distribution.png")


def plot_savings_trend(savings_df: pd.DataFrame) -> None:
    """
    Create line chart of monthly savings trend.

    Parameters
    ----------
    savings_df : pd.DataFrame
        Monthly savings data with columns [Month, Savings]
    """
    fig = plt.figure(figsize=(12, 6))
    colors = ["#06A77D" if x >= 0 else "#D41159" for x in savings_df["Savings"]]
    plt.bar(savings_df["Month"], savings_df["Savings"], color=colors, alpha=0.7)
    plt.axhline(y=0, color="black", linestyle="-", linewidth=0.8)
    plt.title("Monthly Savings Trend", fontsize=16, fontweight="bold")
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("Savings ($)", fontsize=12)
    plt.grid(True, alpha=0.3, axis="y")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    _save_and_close(fig, "savings_trend.png")


def plot_weekend_weekday_comparison(weekday: float, weekend: float) -> None:
    """
    Create comparison chart of weekday vs weekend spending.

    Parameters
    ----------
    weekday : float
        Total weekday expenses
    weekend : float
        Total weekend expenses
    """
    fig = plt.figure(figsize=(8, 6))
    categories = ["Weekday", "Weekend"]
    amounts = [weekday, weekend]
    colors = ["#FF6B6B", "#4ECDC4"]
    bars = plt.bar(categories, amounts, color=colors, alpha=0.8, edgecolor="black", linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:,.0f}', ha='center', va='bottom', fontsize=12, fontweight="bold")
    
    plt.title("Weekday vs Weekend Spending", fontsize=16, fontweight="bold")
    plt.ylabel("Total Expenses ($)", fontsize=12)
    plt.grid(True, alpha=0.3, axis="y")
    plt.tight_layout()
    _save_and_close(fig, "weekday_weekend_comparison.png")


# =====================================================================
# REPORT GENERATION & EXPORT
# =====================================================================

def budget_recommendations(df: pd.DataFrame, expense_threshold: float = 0.30) -> None:
    """
    Print spending recommendations for categories exceeding threshold.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe
    expense_threshold : float
        Percentage threshold (default 30%)
    """
    expenses = df[df["Type"] == "Expense"]
    total = expenses["Amount"].sum()
    category_dist = expenses.groupby("Category")["Amount"].sum()
    
    print("\n💡 BUDGET RECOMMENDATIONS:")
    found_issues = False
    for cat, amt in category_dist.items():
        pct = amt / total
        if pct > expense_threshold:
            found_issues = True
            print(f"  ⚠️  {cat}: {pct:.1%} of expenses (${amt:,.2f})")
            print(f"      → Consider reducing spending in '{cat}'")
    
    if not found_issues:
        print("  ✓ All categories are within acceptable ranges!")


def export_summary_to_csv(df: pd.DataFrame, filepath: str = "summary.csv") -> None:
    """
    Exports comprehensive summary report to CSV file with error handling.

    The output file will contain sections:
    - Monthly Expenses
    - Category Expenses
    - Monthly Savings
    - Overall Summary
    """
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)

        monthly = total_monthly_expenses(df).copy()
        category_dist = category_spending_distribution(df).reset_index()
        category_dist.columns = ["Category", "Amount"]
        savings = monthly_savings_trend(df).copy()
        
        total_income, total_expense, total_savings = total_income_expense_savings(df)

        with open(filepath, "w", newline="") as f:
            # Monthly Expenses
            f.write("=== MONTHLY EXPENSES ===\n")
            monthly.to_csv(f, index=False)
            f.write("\n\n")
            
            # Category Distribution
            f.write("=== CATEGORY EXPENSES ===\n")
            category_dist.to_csv(f, index=False)
            f.write("\n\n")
            
            # Monthly Savings
            f.write("=== MONTHLY SAVINGS ===\n")
            savings.to_csv(f, index=False)
            f.write("\n\n")
            
            # Overall Summary
            f.write("=== OVERALL SUMMARY ===\n")
            f.write(f"Total Income,{total_income:,.2f}\n")
            f.write(f"Total Expense,{total_expense:,.2f}\n")
            f.write(f"Total Savings,{total_savings:,.2f}\n")
            f.write(f"Savings Rate,{(total_savings/total_income*100) if total_income > 0 else 0:.1f}%\n")

        print(f"✅ Summary successfully exported to {filepath}")

    except Exception as e:
        print(f"❌ Error exporting summary: {e}")
        raise


def print_analysis_summary(df: pd.DataFrame) -> None:
    """
    Print a formatted summary of the financial analysis.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transactions dataframe
    """
    total_income, total_expense, total_savings = total_income_expense_savings(df)
    weekday_spend, weekend_spend = weekend_weekday_spending(df)
    
    print("\n" + "="*60)
    print("📈 FINANCIAL ANALYSIS SUMMARY")
    print("="*60)
    print(f"Total Transactions: {len(df):,}")
    print(f"Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print("\n💰 INCOME & EXPENSE")
    print(f"  Total Income:     ${total_income:>12,.2f}")
    print(f"  Total Expenses:   ${total_expense:>12,.2f}")
    print(f"  Total Savings:    ${total_savings:>12,.2f}")
    if total_income > 0:
        print(f"  Savings Rate:     {(total_savings/total_income*100):>12.1f}%")
    
    print("\n📊 TOP CATEGORIES")
    top_cats = category_spending_distribution(df).head(3)
    for i, (cat, amt) in enumerate(top_cats.items(), 1):
        print(f"  {i}. {cat:15} ${amt:>10,.2f}")
    
    print("\n📅 WEEKDAY vs WEEKEND")
    print(f"  Weekday Spending: ${weekday_spend:>10,.2f}")
    print(f"  Weekend Spending: ${weekend_spend:>10,.2f}")
    
    print("="*60 + "\n")
