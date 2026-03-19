"""
Entry point for the Finanalyzer - Personal Finance Analyzer project.

This script orchestrates:
1. Synthetic financial data generation
2. Data cleaning and validation
3. Comprehensive financial analysis
4. Visualization generation
5. Summary report export
"""

import os
import sys
import argparse
import pandas as pd
from pathlib import Path

# Import analysis functions
from data_generation import generate_transactions, save_transactions_to_csv
from analysis import (
    clean_data,
    total_monthly_expenses,
    category_spending_distribution,
    payment_mode_usage,
    monthly_savings_trend,
    weekend_weekday_spending,
    total_income_expense_savings,
    top_expense_transactions,
    plot_category_expenses,
    plot_monthly_expenses,
    plot_payment_mode_distribution,
    plot_savings_trend,
    plot_weekend_weekday_comparison,
    export_summary_to_csv,
    budget_recommendations,
    print_analysis_summary,
)


def ensure_directories() -> None:
    """Ensure all required directories exist."""
    os.makedirs("plots", exist_ok=True)
    print("✓ Directories initialized")


def load_or_generate_data(input_csv: str = None, num_records: int = 150) -> pd.DataFrame:
    """
    Load existing transaction data or generate synthetic data.

    Parameters
    ----------
    input_csv : str, optional
        Path to existing CSV file. If None, data will be generated.
    num_records : int
        Number of records to generate if creating new data.

    Returns
    -------
    pd.DataFrame
        Transaction dataframe
    """
    try:
        if input_csv and os.path.exists(input_csv):
            print(f"\n📂 Loading transactions from {input_csv}...")
            df = pd.read_csv(input_csv)
            print(f"✓ Loaded {len(df)} transactions")
        else:
            print(f"\n🔄 Generating {num_records} synthetic transactions...")
            df = generate_transactions(num_records=num_records)
            save_transactions_to_csv(df, "transactions.csv")
        
        return df

    except Exception as e:
        print(f"❌ Error loading/generating data: {e}")
        sys.exit(1)


def run_analysis(df: pd.DataFrame) -> dict:
    """
    Run comprehensive analysis on transaction data.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transaction dataframe

    Returns
    -------
    dict
        Dictionary containing analysis results
    """
    print("\n🔍 Running Analysis...")
    print("-" * 60)
    
    try:
        # Core analysis functions
        monthly_expenses = total_monthly_expenses(df)
        category_dist = category_spending_distribution(df)
        payment_modes = payment_mode_usage(df)
        savings_trend = monthly_savings_trend(df)
        weekday_spend, weekend_spend = weekend_weekday_spending(df)
        total_income, total_expense, total_savings = total_income_expense_savings(df)
        top_expenses = top_expense_transactions(df, top_n=5)

        results = {
            "monthly_expenses": monthly_expenses,
            "category_distribution": category_dist,
            "payment_modes": payment_modes,
            "savings_trend": savings_trend,
            "weekday_spending": weekday_spend,
            "weekend_spending": weekend_spend,
            "total_income": total_income,
            "total_expense": total_expense,
            "total_savings": total_savings,
            "top_expenses": top_expenses,
        }

        print("✓ Analysis complete")
        return results

    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        sys.exit(1)


def generate_visualizations(results: dict) -> None:
    """
    Generate all visualization plots.

    Parameters
    ----------
    results : dict
        Dictionary containing analysis results
    """
    print("\n📊 Generating Visualizations...")
    print("-" * 60)
    
    try:
        plot_category_expenses(results["category_distribution"])
        plot_monthly_expenses(results["monthly_expenses"])
        plot_payment_mode_distribution(results["payment_modes"])
        plot_savings_trend(results["savings_trend"])
        plot_weekend_weekday_comparison(
            results["weekday_spending"],
            results["weekend_spending"]
        )
        print("✓ All visualizations generated")

    except Exception as e:
        print(f"❌ Error generating visualizations: {e}")
        sys.exit(1)


def export_results(df: pd.DataFrame, summary_path: str = "summary.csv") -> None:
    """
    Export analysis results and generate reports.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned transaction dataframe
    summary_path : str
        Path to save summary CSV
    """
    print("\n💾 Exporting Results...")
    print("-" * 60)
    
    try:
        export_summary_to_csv(df, summary_path)
        print("✓ Results exported successfully")

    except Exception as e:
        print(f"❌ Error exporting results: {e}")
        sys.exit(1)


def main(
    input_csv: str = None,
    num_records: int = 150,
    summary_path: str = "summary.csv",
    skip_visualizations: bool = False,
):
    """
    Main orchestration function for the Personal Finance Analyzer.

    Parameters
    ----------
    input_csv : str, optional
        Path to existing transaction CSV file
    num_records : int
        Number of synthetic transactions to generate (default: 150)
    summary_path : str
        Output path for summary CSV (default: "summary.csv")
    skip_visualizations : bool
        If True, skip visualization generation
    """
    print("\n" + "=" * 60)
    print("💼 FINANALYZER - Personal Finance Analyzer")
    print("=" * 60)

    # Setup
    ensure_directories()

    # Data loading/generation
    df = load_or_generate_data(input_csv, num_records)

    # Data cleaning
    print("\n🧹 Cleaning Data...")
    df = clean_data(df)

    # Analysis
    results = run_analysis(df)

    # Visualizations
    if not skip_visualizations:
        generate_visualizations(results)
    else:
        print("\n⏭️  Skipping visualizations (--skip-viz flag set)")

    # Export results
    export_results(df, summary_path)

    # Print summary
    print_analysis_summary(df)

    # Budget recommendations
    budget_recommendations(df, expense_threshold=0.30)

    print("\n" + "=" * 60)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 60)
    print("\n📊 Generated Artifacts:")
    print(f"  • transactions.csv - Raw transaction data")
    print(f"  • {summary_path} - Summary report")
    print(f"  • plots/ - Visualization images")
    print("\n🚀 Next Steps:")
    print("  1. Review summary.csv for detailed breakdown")
    print("  2. Check plots/ folder for visualizations")
    print("  3. Run 'streamlit run app.py' for interactive dashboard (optional)")
    print("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Personal Finance Analyzer - Analyze your spending patterns",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Generate and analyze synthetic data
  python main.py --records 200      # Generate 200 transactions
  python main.py --input mydata.csv # Analyze existing CSV file
  python main.py --skip-viz         # Skip visualization generation
        """,
    )

    parser.add_argument(
        "--input",
        type=str,
        dest="input_csv",
        default=None,
        help="Path to existing transaction CSV file (optional)",
    )

    parser.add_argument(
        "--records",
        type=int,
        dest="num_records",
        default=150,
        help="Number of synthetic transactions to generate (default: 150)",
    )

    parser.add_argument(
        "--output",
        type=str,
        dest="summary_path",
        default="summary.csv",
        help="Output path for summary CSV (default: summary.csv)",
    )

    parser.add_argument(
        "--skip-viz",
        action="store_true",
        dest="skip_visualizations",
        help="Skip visualization generation",
    )

    args = parser.parse_args()

    main(
        input_csv=args.input_csv,
        num_records=args.num_records,
        summary_path=args.summary_path,
        skip_visualizations=args.skip_visualizations,
    )
