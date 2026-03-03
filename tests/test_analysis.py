import pandas as pd
import os
import tempfile

from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
    calculate_insights,
    budget_recommendations,
    export_summary_to_csv,
)


def make_sample_df():
    data = {
        "Date": [
            "2025-01-01",
            "2025-01-02",
            "2025-02-15",
            "2025-02-16",
        ],
        "Amount": [100, 200, 300, 400],
        "Category": ["Food", "Travel", "Food", "Rent"],
        "Payment_Mode": ["Cash", "Card", "Cash", "Card"],
        "Type": ["Expense", "Expense", "Income", "Expense"],
    }
    return pd.DataFrame(data)


def test_clean_data_drops_invalid():
    df = pd.DataFrame(
        {
            "Date": ["2020-01-01", "notadate"],
            "Amount": ["100", "abc"],
            "Category": ["Food", None],
            "Type": ["Expense", "Expense"],
        }
    )
    cleaned = clean_data(df)
    # second row should be dropped due to invalid date/amount/category
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["Category"] == "Food"


def test_total_monthly_expenses():
    df = make_sample_df()
    result = total_monthly_expenses(clean_data(df))
    # only expense rows count: 100+200+400=700 over two months
    assert "Amount" in result.columns
    assert result["Amount"].sum() == 700


def test_category_spending_distribution():
    df = make_sample_df()
    series = category_spending_distribution(clean_data(df))
    assert series["Food"] == 100


def test_payment_mode_usage():
    df = make_sample_df()
    series = payment_mode_usage(clean_data(df))
    assert round(series.sum(), 1) == 100.0


def test_monthly_savings_trend():
    df = make_sample_df()
    savings = monthly_savings_trend(clean_data(df))
    assert "Savings" in savings.columns


def test_weekend_weekday_spending():
    df = make_sample_df()
    weekday, weekend = weekend_weekday_spending(clean_data(df))
    # dates 2025-01-01 (Wed) and 01-02 (Thu) and 02-16(Sun) are expenses
    assert weekday > 0
    assert weekend >= 0


def test_calculate_insights():
    df = make_sample_df()
    insights = calculate_insights(clean_data(df))
    assert "highest_spending_category" in insights
    assert insights["average_monthly_expense"] >= 0


def test_budget_recommendations(capsys):
    df = make_sample_df()
    budget_recommendations(clean_data(df))
    captured = capsys.readouterr().out
    # our simple dataset has Rent consuming more than 30% of expenses
    assert "Rent" in captured or "Warning" in captured


def test_export_summary_to_csv(tmp_path):
    df = make_sample_df()
    output_file = tmp_path / "out.csv"
    export_summary_to_csv(clean_data(df), str(output_file))
    assert output_file.exists()
    content = output_file.read_text()
    assert "Monthly Expenses" in content
    assert "Category Expenses" in content
    assert "Monthly Savings" in content
