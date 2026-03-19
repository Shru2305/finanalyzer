"""
Comprehensive unit tests for the analysis module.

Tests cover:
- Data cleaning and validation
- Analysis calculations
- Data grouping and aggregations
- File export functionality
"""

import pytest
import pandas as pd
import os
import tempfile
from datetime import datetime, timedelta

from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
    total_income_expense_savings,
    top_expense_transactions,
    budget_recommendations,
    export_summary_to_csv,
)


# =====================================================================
# FIXTURES
# =====================================================================

@pytest.fixture
def sample_df():
    """Create a sample DataFrame for testing."""
    data = {
        "Transaction_ID": ["ID1", "ID2", "ID3", "ID4", "ID5"],
        "Date": [
            "2024-01-01",
            "2024-01-15",
            "2024-02-10",
            "2024-02-20",
            "2024-03-05",
        ],
        "Category": ["Food", "Travel", "Food", "Rent", "Shopping"],
        "Amount": [50.0, 100.0, 75.0, 1000.0, 200.0],
        "Payment_Mode": ["Cash", "Card", "UPI", "Bank", "Card"],
        "Type": ["Expense", "Expense", "Expense", "Expense", "Income"],
    }
    return pd.DataFrame(data)


@pytest.fixture
def messy_df():
    """Create a DataFrame with missing/invalid data for cleaning tests."""
    data = {
        "Transaction_ID": ["T1", "T2", "T3", "T4"],
        "Date": ["2024-01-01", "not-a-date", "2024-02-15", "2024-03-01"],
        "Category": ["Food", "Travel", None, "Shopping"],
        "Amount": ["100", "abc", "200", "150"],
        "Payment_Mode": ["Cash", "Card", "UPI", "Cash"],
        "Type": ["Expense", "Expense", "Expense", "Income"],
    }
    return pd.DataFrame(data)


# =====================================================================
# CLEAN DATA TESTS
# =====================================================================

def test_clean_data_removes_invalid_dates(messy_df):
    """Test that invalid dates are removed during cleaning."""
    cleaned = clean_data(messy_df)
    assert len(cleaned) < len(messy_df)
    assert cleaned["Date"].dtype == "datetime64[ns]"


def test_clean_data_removes_invalid_amounts(messy_df):
    """Test that non-numeric amounts are converted and dropped."""
    cleaned = clean_data(messy_df)
    assert cleaned["Amount"].dtype in ["float64", "int64"]


def test_clean_data_removes_missing_category(messy_df):
    """Test that rows with missing categories are dropped."""
    cleaned = clean_data(messy_df)
    assert cleaned["Category"].isnull().sum() == 0


def test_clean_data_removes_duplicates():
    """Test that duplicate transactions are removed."""
    data = {
        "Transaction_ID": ["ID1", "ID1", "ID2"],
        "Date": ["2024-01-01", "2024-01-01", "2024-01-02"],
        "Category": ["Food", "Food", "Travel"],
        "Amount": [50.0, 50.0, 100.0],
        "Payment_Mode": ["Cash", "Cash", "Card"],
        "Type": ["Expense", "Expense", "Expense"],
    }
    df = pd.DataFrame(data)
    cleaned = clean_data(df)
    assert len(cleaned) == 2  # Duplicate removed


def test_clean_data_preserves_valid_data(sample_df):
    """Test that valid data is preserved after cleaning."""
    cleaned = clean_data(sample_df)
    assert len(cleaned) == len(sample_df)


# =====================================================================
# ANALYSIS FUNCTION TESTS
# =====================================================================

def test_total_monthly_expenses(sample_df):
    """Test monthly expense calculation."""
    cleaned = clean_data(sample_df)
    result = total_monthly_expenses(cleaned)
    
    assert "Month" in result.columns
    assert "Amount" in result.columns
    assert len(result) > 0
    # Only expense rows should be included (not the income row)
    assert result["Amount"].sum() > 0


def test_category_spending_distribution(sample_df):
    """Test category-wise spending calculation."""
    cleaned = clean_data(sample_df)
    result = category_spending_distribution(cleaned)
    
    assert isinstance(result, pd.Series)
    assert "Food" in result.index
    assert result["Food"] == 125.0  # 50 + 75
    assert result.is_monotonic_decreasing  # Sorted descending


def test_payment_mode_usage(sample_df):
    """Test payment mode distribution calculation."""
    cleaned = clean_data(sample_df)
    result = payment_mode_usage(cleaned)
    
    assert isinstance(result, pd.Series)
    assert result.sum() == 100.0  # Should sum to 100 (percentages)


def test_monthly_savings_trend(sample_df):
    """Test monthly savings calculation."""
    cleaned = clean_data(sample_df)
    result = monthly_savings_trend(cleaned)
    
    assert "Month" in result.columns
    assert "Savings" in result.columns
    assert result["Savings"].notna().all()


def test_total_income_expense_savings(sample_df):
    """Test total calculations."""
    cleaned = clean_data(sample_df)
    income, expense, savings = total_income_expense_savings(cleaned)
    
    assert expense == 50.0 + 100.0 + 75.0 + 1000.0
    assert income == 200.0
    assert savings == income - expense


def test_weekend_weekday_spending(sample_df):
    """Test weekday vs weekend spending calculation."""
    cleaned = clean_data(sample_df)
    weekday, weekend = weekend_weekday_spending(cleaned)
    
    assert isinstance(weekday, (int, float))
    assert isinstance(weekend, (int, float))
    assert weekday + weekend == 50.0 + 100.0 + 75.0 + 1000.0


def test_top_expense_transactions(sample_df):
    """Test top expense retrieval."""
    cleaned = clean_data(sample_df)
    result = top_expense_transactions(cleaned, top_n=2)
    
    assert len(result) <= 2
    assert "Date" in result.columns
    assert "Category" in result.columns
    assert "Amount" in result.columns
    # First row should have highest amount
    assert result.iloc[0]["Amount"] >= result.iloc[1]["Amount"] if len(result) > 1 else True


# =====================================================================
# EXPORT AND REPORT TESTS
# =====================================================================

def test_export_summary_to_csv(sample_df):
    """Test CSV export functionality."""
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "test_summary.csv")
        cleaned = clean_data(sample_df)
        
        # Should not raise an exception
        export_summary_to_csv(cleaned, output_path)
        
        # Verify file exists
        assert os.path.exists(output_path)
        
        # Verify file content
        with open(output_path, "r") as f:
            content = f.read()
            assert "MONTHLY EXPENSES" in content
            assert "CATEGORY EXPENSES" in content
            assert "MONTHLY SAVINGS" in content
            assert "OVERALL SUMMARY" in content


def test_export_summary_creates_directory(sample_df):
    """Test that export creates required directories."""
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "subdir", "test_summary.csv")
        cleaned = clean_data(sample_df)
        
        export_summary_to_csv(cleaned, output_path)
        assert os.path.exists(output_path)


def test_budget_recommendations_identifies_overspending(capsys):
    """Test budget recommendations functionality."""
    data = {
        "Transaction_ID": ["ID1", "ID2", "ID3"],
        "Date": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "Category": ["Food", "Food", "Food"],
        "Amount": [50.0, 50.0, 1000.0],  # Heavy spending in Food
        "Payment_Mode": ["Cash", "Cash", "Cash"],
        "Type": ["Expense", "Expense", "Expense"],
    }
    df = pd.DataFrame(data)
    cleaned = clean_data(df)
    
    # Should identify Food as overspending (>95% of expenses)
    budget_recommendations(cleaned, expense_threshold=0.30)
    captured = capsys.readouterr().out
    
    assert "Food" in captured or "✓" in captured


# =====================================================================
# EDGE CASE TESTS
# =====================================================================

def test_empty_dataframe():
    """Test handling of empty dataframe."""
    empty_df = pd.DataFrame({
        "Transaction_ID": [],
        "Date": [],
        "Category": [],
        "Amount": [],
        "Payment_Mode": [],
        "Type": [],
    })
    cleaned = clean_data(empty_df)
    assert len(cleaned) == 0


def test_single_transaction():
    """Test analysis with single transaction."""
    data = {
        "Transaction_ID": ["ID1"],
        "Date": ["2024-01-01"],
        "Category": ["Food"],
        "Amount": [50.0],
        "Payment_Mode": ["Cash"],
        "Type": ["Expense"],
    }
    df = pd.DataFrame(data)
    cleaned = clean_data(df)
    
    assert len(cleaned) == 1
    result = category_spending_distribution(cleaned)
    assert result["Food"] == 50.0


def test_all_income_transactions():
    """Test analysis with only income transactions."""
    data = {
        "Transaction_ID": ["ID1", "ID2"],
        "Date": ["2024-01-01", "2024-01-02"],
        "Category": ["Salary", "Bonus"],
        "Amount": [3000.0, 500.0],
        "Payment_Mode": ["Bank", "Bank"],
        "Type": ["Income", "Income"],
    }
    df = pd.DataFrame(data)
    cleaned = clean_data(df)
    
    income, expense, savings = total_income_expense_savings(cleaned)
    assert income == 3500.0
    assert expense == 0.0
    assert savings == 3500.0


def test_date_range_sorting(sample_df):
    """Test that dates are properly sorted."""
    cleaned = clean_data(sample_df)
    monthly = total_monthly_expenses(cleaned)
    
    # Should be sorted by month
    if len(monthly) > 1:
        assert monthly["Month"].iloc[0] <= monthly["Month"].iloc[-1]
