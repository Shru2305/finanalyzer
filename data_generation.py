"""Module responsible for generating a synthetic financial transactions dataset."""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import uuid


def generate_transactions(num_records: int = 1000) -> pd.DataFrame:
    """Generate a synthetic dataset of financial transactions.

    Parameters
    ----------
    num_records : int
        Number of transactions to generate.

    Returns
    -------
    pd.DataFrame
        DataFrame containing synthetic transactions.
    """

    categories = [
        "Food",
        "Travel",
        "Rent",
        "Shopping",
        "Entertainment",
        "Utilities",
        "Healthcare",
        "Other",
    ]
    payment_modes = ["UPI", "Credit Card", "Debit Card", "Cash"]
    types = ["Expense", "Income"]

    records = []
   
    # create a range of dates (last two years) for random sampling
    start_date = datetime.now() - timedelta(days=365 * 2)

    for i in range(num_records):
        transaction_id = str(uuid.uuid4())
        date = start_date + timedelta(days=random.randint(0, 365 * 2))
        category = random.choice(categories)
        payment_mode = random.choice(payment_modes)
        # assume expenses and incomes have different amount distributions
        if random.random() < 0.8:
            # expense
            amount = round(random.uniform(5, 500), 2)
            ttype = "Expense"
        else:
            # income
            amount = round(random.uniform(100, 5000), 2)
            ttype = "Income"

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
    return df
