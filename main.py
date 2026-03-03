"""Entry point for the Personal Finance Spending Pattern Analyzer project."""

import os
import argparse
import pandas as pd
from data_generation import generate_transactions
from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
    plot_category_expenses,
    plot_payment_mode_pie,
    plot_monthly_trend,
    calculate_insights,
    budget_recommendations,
    export_summary_to_csv,
)


def main(
    output_csv: str = "summary.csv",
    input_csv: str | None = None,
    num_records: int = 1000,
):
    # 1. obtain data
    if input_csv:
        print(f"Loading transaction data from {input_csv}...")
        df = pd.read_csv(input_csv)
    else:
        print("Generating synthetic transaction data...")
        df = generate_transactions(num_records)

        # optionally, save raw data for inspection
        raw_path = "transactions.csv"
        df.to_csv(raw_path, index=False)
        print(f"Raw dataset saved to {raw_path}")

    # 2. clean data
    df = clean_data(df)

    # 3. compute metrics / EDA
    monthly = total_monthly_expenses(df)
    category_dist = category_spending_distribution(df)
    payment_usage = payment_mode_usage(df)
    savings = monthly_savings_trend(df)
    weekday, weekend = weekend_weekday_spending(df)

    # 4. print insights
    insights = calculate_insights(df)
    print("\n=== Key Insights ===")
    print(f"Highest spending category: {insights['highest_spending_category']}")
    print(f"Average monthly expense: {insights['average_monthly_expense']:.2f}")
    print(f"Best month for savings: {insights['best_month_for_savings']}")
    print(f"Weekday vs weekend spending: {weekday:.2f} / {weekend:.2f}")

    # budget recommendations
    budget_recommendations(df)

    # 5. visualizations
    plot_category_expenses(category_dist)
    plot_payment_mode_pie(payment_usage)
    plot_monthly_trend(monthly, "Amount", "Monthly Expense Trend")
    plot_monthly_trend(savings, "Savings", "Monthly Savings")

    # 6. export summary
    export_summary_to_csv(df, output_csv)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Personal Finance Spending Pattern Analyzer"
    )
    parser.add_argument(
        "--output", "-o", help="Summary CSV file path", default="summary.csv"
    )
    parser.add_argument(
        "--input", "-i", help="Path to existing transactions CSV. If provided, skips synthetic generation.",
        default=None,
    )
    parser.add_argument(
        "--records", "-n", type=int,
        help="Number of synthetic transactions to generate when no input file is given",
        default=1000,
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    main(
        output_csv=args.output,
        input_csv=args.input,
        num_records=args.records,
    )
