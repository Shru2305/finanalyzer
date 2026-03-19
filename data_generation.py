"""Module responsible for generating a synthetic financial transactions dataset."""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import uuid
import os


def generate_transactions(num_records: int = 150) -> pd.DataFrame:
    """
    Generate a synthetic dataset of financial transactions with realistic patterns.

    This function creates realistic financial transactions with:
    - Realistic date distribution over 2 years
    - Category-based amount ranges
    - Payment mode distribution
    - 80% expenses vs 20% income ratio

    Parameters
    ----------
    num_records : int
        Number of transactions to generate. Default is 150.

    Returns
    -------
    pd.DataFrame
        DataFrame containing synthetic transactions with columns:
        - Transaction_ID: Unique identifier
        - Date: Transaction date (YYYY-MM-DD format)
        - Category: Expense/Income category
        - Payment_Mode: Payment method used
        - Amount: Transaction amount in currency units
        - Type: 'Expense' or 'Income'
    """

    # Define realistic categories for expenses and income
    expense_categories = [
        "Food",
        "Travel",
        "Rent",
        "Shopping",
        "Entertainment",
        "Utilities",
        "Healthcare",
        "Other",
    ]
    income_categories = ["Salary", "Freelance", "Investment", "Bonus"]
    payment_modes = ["UPI", "Credit Card", "Debit Card", "Cash"]

    # Category-specific amount ranges for realistic data
    category_ranges = {
        "Food": (50, 500),
        "Travel": (100, 2000),
        "Rent": (5000, 15000),
        "Shopping": (200, 3000),
        "Entertainment": (100, 1000),
        "Utilities": (500, 2000),
        "Healthcare": (200, 5000),
        "Other": (50, 500),
        "Salary": (30000, 80000),
        "Freelance": (5000, 50000),
        "Investment": (1000, 10000),
        "Bonus": (5000, 50000),
    }

    records = []
    start_date = datetime.now() - timedelta(days=365 * 2)

    for i in range(num_records):
        transaction_id = str(uuid.uuid4())
        
        # Random date within 2-year window
        date = start_date + timedelta(days=random.randint(0, 365 * 2))
        
        # 80% expenses, 20% income
        is_expense = random.random() < 0.8
        
        if is_expense:
            category = random.choice(expense_categories)
            ttype = "Expense"
            payment_mode = random.choice(payment_modes)
        else:
            category = random.choice(income_categories)
            ttype = "Income"
            payment_mode = random.choice(["Bank Transfer", "Check", "Other"])

        # Use category-specific ranges for realistic amounts
        min_amt, max_amt = category_ranges.get(category, (50, 1000))
        amount = round(random.uniform(min_amt, max_amt), 2)

        records.append(
            {
                "Transaction_ID": transaction_id,
                "Date": date.strftime("%Y-%m-%d"),
                "Category": category,
                "Payment_Mode": payment_mode,
                "Amount": amount,
                "Type": ttype,
            }
        )

    df = pd.DataFrame(records)
    
    # Sort by date for chronological order
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
    
    return df


def save_transactions_to_csv(df: pd.DataFrame, filepath: str = "transactions.csv") -> None:
    """
    Save generated transactions to a CSV file with error handling.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame containing transactions
    filepath : str
        Output file path. Default is "transactions.csv"

    Raises
    ------
    ValueError
        If DataFrame is empty
    Exception
        Any other error during file write
    """
    try:
        if df.empty:
            raise ValueError("Cannot save empty DataFrame")

        # Ensure directory exists
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)

        df.to_csv(filepath, index=False)
        print(f"✅ {len(df)} transactions saved to {filepath}")

    except Exception as e:
        print(f"❌ Error saving transactions: {e}")
        raise


if __name__ == "__main__":
    # Example usage: generate and save transactions
    print("📊 Generating synthetic financial transactions...")
    df = generate_transactions(num_records=180)
    print(f"Generated {len(df)} transactions")
    print("\nSample transactions:")
    print(df.head(10))
    
    save_transactions_to_csv(df)
    print("\n✅ Data generation complete!")
