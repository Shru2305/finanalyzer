"""Analysis module containing functions for cleaning, examining and visualizing transaction data."""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple


# -------------------------------------------------------------
# Data cleaning helpers
# -------------------------------------------------------------

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Perform basic cleaning of the transactions dataframe.

    - convert Date column to datetime
    - ensure Amount is numeric
    - drop or impute missing values
    """

    df = df.copy()
    # convert date
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # amount to numeric
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # simple missing treatment: drop rows with critical missing data
    df = df.dropna(subset=["Date", "Amount", "Category", "Type"])

    return df


# -------------------------------------------------------------
# Exploratory data analysis
# -------------------------------------------------------------

def total_monthly_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """Return a DataFrame with total expense per month."""

    expenses = df[df["Type"] == "Expense"].copy()
    expenses["Month"] = expenses["Date"].dt.to_period("M")
    summary = expenses.groupby("Month")["Amount"].sum().reset_index()
    summary["Month"] = summary["Month"].dt.to_timestamp()
    return summary


def category_spending_distribution(df: pd.DataFrame) -> pd.Series:
    """Return total spend per category (expenses only)."""
    expenses = df[df["Type"] == "Expense"]
    return expenses.groupby("Category")["Amount"].sum().sort_values(ascending=False)


def payment_mode_usage(df: pd.DataFrame) -> pd.Series:
    """Return percentage usage of each payment mode."""
    return df["Payment_Mode"].value_counts(normalize=True) * 100


def monthly_savings_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Return savings per month (income - expense)."""
    df = df.copy()
    df["Month"] = df["Date"].dt.to_period("M")
    pivot = df.pivot_table(
        index="Month", columns="Type", values="Amount", aggfunc="sum", fill_value=0
    )
    pivot["Savings"] = pivot.get("Income", 0) - pivot.get("Expense", 0)
    result = pivot[["Savings"]].reset_index()
    result["Month"] = result["Month"].dt.to_timestamp()
    return result


def weekend_weekday_spending(df: pd.DataFrame) -> Tuple[float, float]:
    """Return tuple (weekday_spend, weekend_spend) for expenses."""
    expenses = df[df["Type"] == "Expense"].copy()
    expenses["Weekday"] = expenses["Date"].dt.weekday
    weekday = expenses[expenses["Weekday"] < 5]["Amount"].sum()
    weekend = expenses[expenses["Weekday"] >= 5]["Amount"].sum()
    return weekday, weekend


# -------------------------------------------------------------
# Visualization helpers
# -------------------------------------------------------------

import os

PLOT_DIR = "plots"
# ensure directory exists when module is imported
os.makedirs(PLOT_DIR, exist_ok=True)

def _save_and_close(fig, name: str):
    path = os.path.join(PLOT_DIR, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print(f"Plot saved to {path}")


def plot_category_expenses(category_series: pd.Series):
    fig = plt.figure(figsize=(8, 6))
    sns.barplot(x=category_series.index, y=category_series.values, palette="viridis")
    plt.xticks(rotation=45)
    plt.ylabel("Total Spent")
    plt.title("Category-wise Expenses")
    plt.tight_layout()
    _save_and_close(fig, "category_expenses.png")


def plot_payment_mode_pie(usage_series: pd.Series):
    fig = plt.figure(figsize=(6, 6))
    usage_series.plot.pie(autopct="%.1f%%", startangle=90)
    plt.ylabel("")
    plt.title("Payment Mode Usage")
    plt.tight_layout()
    _save_and_close(fig, "payment_mode_pie.png")


def plot_monthly_trend(monthly_df: pd.DataFrame, column: str, title: str):
    fig = plt.figure(figsize=(10, 5))
    sns.lineplot(data=monthly_df, x="Month", y=column, marker="o")
    plt.title(title)
    plt.ylabel(column)
    plt.xticks(rotation=45)
    plt.tight_layout()
    filename = f"{title.lower().replace(' ', '_')}.png"
    _save_and_close(fig, filename)


# -------------------------------------------------------------
# Insight utilities
# -------------------------------------------------------------

def calculate_insights(df: pd.DataFrame) -> dict:
    insights = {}

    category_dist = category_spending_distribution(df)
    insights["highest_spending_category"] = category_dist.idxmax()

    monthly = total_monthly_expenses(df)
    insights["average_monthly_expense"] = monthly["Amount"].mean()

    savings = monthly_savings_trend(df)
    if not savings.empty:
        insights["best_month_for_savings"] = savings.loc[
            savings["Savings"].idxmax(), "Month"
        ].strftime("%Y-%m")
    else:
        insights["best_month_for_savings"] = None

    return insights


def budget_recommendations(df: pd.DataFrame):
    """Prints warning if a category exceeds 30% of total expenses."""
    expenses = df[df["Type"] == "Expense"]
    total = expenses["Amount"].sum()
    category_dist = expenses.groupby("Category")["Amount"].sum()
    for cat, amt in category_dist.items():
        if amt / total > 0.30:
            print(f"⚠️  Warning: {cat} accounts for {amt/total:.1%} of all expenses.")
            print(f"   Consider reducing spending in '{cat}'.")


def export_summary_to_csv(df: pd.DataFrame, filepath: str):
    """Exports aggregated summaries to a CSV file.

    The output file will contain a few sections separated by blank lines so
    that the user can inspect monthly totals, category breakdowns and savings.
    """
    monthly = total_monthly_expenses(df).copy()
    category_dist = category_spending_distribution(df).reset_index()
    category_dist.columns = ["Category", "Amount"]
    savings = monthly_savings_trend(df).copy()

    with open(filepath, "w", newline="") as f:
        f.write("Monthly Expenses\n")
        monthly.to_csv(f, index=False)
        f.write("\n")
        f.write("Category Expenses\n")
        category_dist.to_csv(f, index=False)
        f.write("\n")
        f.write("Monthly Savings\n")
        savings.to_csv(f, index=False)

    print(f"Summary exported to {filepath}")


# -------------------------------------------------------------
# End of module
# -------------------------------------------------------------
