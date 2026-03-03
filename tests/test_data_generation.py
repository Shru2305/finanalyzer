import pandas as pd
from data_generation import generate_transactions


def test_generate_transactions_length():
    df = generate_transactions(50)
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 50


def test_generate_transactions_columns():
    df = generate_transactions(10)
    expected = {
        "Transaction_ID",
        "Date",
        "Category",
        "Payment_Mode",
        "Amount",
        "Type",
    }
    assert set(df.columns) == expected


def test_generate_transactions_types():
    df = generate_transactions(20)
    # date column should be string in ISO format
    assert df["Date"].dtype == object
    assert df["Amount"].dtype in (float, object, "float64")
    assert df["Type"].isin(["Expense", "Income"]).all()
