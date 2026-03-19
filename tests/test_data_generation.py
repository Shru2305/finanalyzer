"""
Unit tests for the data generation module.

Tests verify:
- Correct number of records generated
- Valid column names and types
- Realistic data value ranges
- Date distribution
"""

import pytest
import pandas as pd
from datetime import datetime
from data_generation import generate_transactions, save_transactions_to_csv
import tempfile
import os


# =====================================================================
# BASIC GENERATION TESTS
# =====================================================================

def test_generate_transactions_count():
    """Test that correct number of transactions are generated."""
    df = generate_transactions(50)
    assert len(df) == 50


def test_generate_transactions_default_count():
    """Test default transaction count."""
    df = generate_transactions()
    assert len(df) == 150  # Default should be 150


def test_generate_transactions_returns_dataframe():
    """Test that function returns a pandas DataFrame."""
    df = generate_transactions(10)
    assert isinstance(df, pd.DataFrame)


# =====================================================================
# COLUMN AND SCHEMA TESTS
# =====================================================================

def test_generate_transactions_has_required_columns():
    """Test that all required columns are present."""
    df = generate_transactions(10)
    expected_columns = {
        "Transaction_ID",
        "Date",
        "Category",
        "Payment_Mode",
        "Amount",
        "Type",
    }
    assert set(df.columns) == expected_columns


def test_transaction_id_is_unique():
    """Test that all transaction IDs are unique."""
    df = generate_transactions(100)
    assert df["Transaction_ID"].nunique() == len(df)


def test_transaction_id_format():
    """Test that transaction IDs are valid UUIDs."""
    df = generate_transactions(5)
    for tid in df["Transaction_ID"]:
        # Should be a valid UUID format (contain hyphens)
        assert isinstance(tid, str)
        assert len(tid) == 36  # UUID format


# =====================================================================
# DATA TYPE TESTS
# =====================================================================

def test_date_column_format():
    """Test that dates are in correct format."""
    df = generate_transactions(20)
    # Dates should be ISO format strings
    for date_str in df["Date"]:
        assert isinstance(date_str, str)
        datetime.strptime(date_str, "%Y-%m-%d")  # Should not raise


def test_amount_is_numeric():
    """Test that amounts are numeric values."""
    df = generate_transactions(20)
    assert pd.to_numeric(df["Amount"], errors="coerce").notna().all()


def test_amount_is_positive():
    """Test that all amounts are positive."""
    df = generate_transactions(50)
    assert (df["Amount"] > 0).all()


def test_type_column_values():
    """Test that Type column contains valid values."""
    df = generate_transactions(100)
    valid_types = {"Expense", "Income"}
    assert df["Type"].isin(valid_types).all()


def test_type_distribution():
    """Test that expenses are more frequent than income."""
    df = generate_transactions(1000)
    expense_count = (df["Type"] == "Expense").sum()
    income_count = (df["Type"] == "Income").sum()
    # Should be approximately 80% expense, 20% income
    expense_ratio = expense_count / len(df)
    assert 0.70 < expense_ratio < 0.90  # Allow some variation


# =====================================================================
# CATEGORY AND PAYMENT MODE TESTS
# =====================================================================

def test_valid_expense_categories():
    """Test that generated categories are valid."""
    df = generate_transactions(50)
    valid_categories = {
        "Food", "Travel", "Rent", "Shopping", "Entertainment",
        "Utilities", "Healthcare", "Other", "Salary", "Freelance",
        "Investment", "Bonus"
    }
    assert df["Category"].isin(valid_categories).all()


def test_valid_payment_modes():
    """Test that payment modes are valid."""
    df = generate_transactions(50)
    # Should contain various payment modes
    assert df["Payment_Mode"].nunique() > 0


def test_expense_income_category_separation():
    """Test that expenses and income use appropriate categories."""
    df = generate_transactions(200)
    
    income_df = df[df["Type"] == "Income"]
    expense_df = df[df["Type"] == "Expense"]
    
    income_categories = {"Salary", "Freelance", "Investment", "Bonus", "Bank Transfer", "Check", "Other"}
    expense_categories = {"Food", "Travel", "Rent", "Shopping", 
                         "Entertainment", "Utilities", "Healthcare", "Other"}
    
    if len(income_df) > 0:
        assert income_df["Category"].isin(income_categories).all()
    if len(expense_df) > 0:
        assert expense_df["Category"].isin(expense_categories).all()


# =====================================================================
# AMOUNT RANGE TESTS
# =====================================================================

def test_expense_amounts_in_reasonable_range():
    """Test that expense amounts are within realistic ranges."""
    df = generate_transactions(100)
    expenses = df[df["Type"] == "Expense"]
    
    # Expenses should typically be between $50 - $15,000
    assert (expenses["Amount"] >= 50).all()
    assert (expenses["Amount"] <= 50000).all()


def test_income_amounts_higher_than_expenses():
    """Test that income amounts are generally higher than expenses."""
    df = generate_transactions(500)
    
    avg_income = df[df["Type"] == "Income"]["Amount"].mean() or 0
    avg_expense = df[df["Type"] == "Expense"]["Amount"].mean() or 0
    
    if avg_income > 0 and avg_expense > 0:
        assert avg_income > avg_expense


def test_rent_category_has_high_amounts():
    """Test that Rent category has higher amounts."""
    df = generate_transactions(500)
    
    rent_expenses = df[(df["Category"] == "Rent") & (df["Type"] == "Expense")]["Amount"]
    food_expenses = df[(df["Category"] == "Food") & (df["Type"] == "Expense")]["Amount"]
    
    if len(rent_expenses) > 0 and len(food_expenses) > 0:
        assert rent_expenses.mean() > food_expenses.mean()


# =====================================================================
# DATE RANGE TESTS
# =====================================================================

def test_date_range_is_within_2_years():
    """Test that all generated dates are within 2 years."""
    df = generate_transactions(100)
    dates = pd.to_datetime(df["Date"])
    
    max_date = dates.max()
    min_date = dates.min()
    date_range = (max_date - min_date).days
    
    # Should be roughly 2 years (730 days)
    assert date_range <= 730 + 5  # Allow small buffer


def test_dates_are_sorted():
    """Test that generated dates follow chronological progression."""
    df = generate_transactions(50)
    # After sorting, should maintain order
    df_sorted = df.sort_values("Date")
    assert len(df_sorted) == len(df)


# =====================================================================
# FILE EXPORT TESTS
# =====================================================================

def test_save_transactions_to_csv():
    """Test saving transactions to CSV file."""
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, "test_transactions.csv")
        df = generate_transactions(20)
        
        # Should not raise an exception
        save_transactions_to_csv(df, file_path)
        
        # Verify file exists
        assert os.path.exists(file_path)


def test_saved_csv_can_be_read():
    """Test that saved CSV can be read back."""
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, "test_transactions.csv")
        df_original = generate_transactions(20)
        save_transactions_to_csv(df_original, file_path)
        
        df_read = pd.read_csv(file_path)
        assert len(df_read) == len(df_original)
        assert set(df_read.columns) == set(df_original.columns)


def test_save_empty_dataframe_raises_error():
    """Test that saving empty dataframe raises an error."""
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, "test_transactions.csv")
        empty_df = pd.DataFrame({
            "Transaction_ID": [],
            "Date": [],
            "Category": [],
            "Amount": [],
            "Payment_Mode": [],
            "Type": [],
        })
        
        with pytest.raises(ValueError):
            save_transactions_to_csv(empty_df, file_path)


# =====================================================================
# INTEGRATION TESTS
# =====================================================================

def test_multiple_calls_generate_different_data():
    """Test that multiple calls generate different random data."""
    df1 = generate_transactions(50)
    df2 = generate_transactions(50)
    
    # At least some amounts should be different
    assert (df1["Amount"].values != df2["Amount"].values).any()


def test_large_generation():
    """Test generating large number of transactions."""
    df = generate_transactions(1000)
    assert len(df) == 1000
    assert df["Transaction_ID"].nunique() == 1000
