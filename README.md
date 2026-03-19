# 💼 Finanalyzer - Personal Finance Analyzer

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/Code%20Style-black-000000.svg)](https://github.com/psf/black)

> A comprehensive personal finance analysis system that generates realistic financial data, performs deep analysis, and provides interactive visualizations to help you understand your spending patterns.

---

## 🎯 Project Overview

Finanalyzer is a production-ready Python application designed to:

1. **Generate** realistic synthetic financial transaction data
2. **Analyze** spending patterns across categories, time periods, and payment methods
3. **Visualize** insights with professional charts and graphs
4. **Forecast** savings trends and identify budget concerns
5. **Export** reports in CSV format for external use

Perfect for:
- 📚 Learning data science with real-world scenarios
- 🎓 Portfolio projects demonstrating Python proficiency
- 💡 Personal finance tracking and analysis
- 🧪 Testing analytics workflows

---

## ✨ Key Features

### 📊 Data Management
- Generate 100-1000 synthetic transactions with realistic patterns
- Support for custom CSV uploads
- Comprehensive data cleaning and validation
- Duplicate detection and removal
- Missing value handling

### 📈 Analysis & Insights
- **Category Analysis**: Breakdown of spending by expense type
- **Temporal Analysis**: Monthly trends and seasonal patterns
- **Payment Mode Distribution**: Usage patterns across payment methods
- **Savings Trends**: Monthly income vs expense tracking
- **Weekday Patterns**: Weekday vs weekend spending comparison
- **Top Transactions**: Identify highest expenses for budget focus

### 🎨 Visualizations
- Category-wise expense bar charts
- Monthly trend line graphs
- Payment mode pie charts
- Savings trend bar charts
- Weekday vs weekend comparison
- High-resolution PNG exports (300 DPI)

### 💰 Budget Features
- Automatic budget recommendations based on spending thresholds
- Category-level spending alerts
- Savings rate calculations
- Income/expense tracking

### 🌐 Interactive Dashboard
- **Streamlit-powered** web interface
- Real-time data filtering and updates
- Multiple analysis views:
  - 📊 Dashboard overview
  - 📈 Detailed analytics
  - 💰 Budget analysis with recommendations
  - 📋 Transaction explorer
  - ℹ️ Help & documentation
- CSV export capabilities
- Responsive design

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/finanalyzer.git
   cd finanalyzer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Option 1: Command-Line Analysis (Recommended for first run)

Generate data and run complete analysis:

```bash
python main.py
```

**Command-line options:**

```bash
# Generate 200 transactions instead of default 150
python main.py --records 200

# Analyze your own CSV file
python main.py --input mydata.csv

# Skip visualization generation
python main.py --skip-viz

# Specify output path for summary
python main.py --output results.csv
```

**Output files generated:**
- `transactions.csv` - Raw transaction data
- `summary.csv` - Detailed analysis report
- `plots/` - Folder containing visualization images

#### Option 2: Interactive Dashboard

Launch the Streamlit web interface:

```bash
streamlit run app.py
```

Then open your browser to the provided URL (typically `http://localhost:8501`)

**Dashboard Features:**
- Load existing data or upload custom CSV
- Explore interactive visualizations
- Filter transactions by type, category, and amount
- View budget recommendations
- Download filtered data

---

## 📁 Project Structure

```
finanalyzer/
├── 📄 main.py                    # CLI entry point (run this first!)
├── 📄 app.py                     # Streamlit dashboard
├── 📄 data_generation.py         # Synthetic data creation
├── 📄 analysis.py                # Analysis & visualization functions
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # This file
├── 📋 .gitignore                 # Git ignore rules
│
├── 📁 tests/                     # Unit tests
│   ├── test_analysis.py          # Analysis tests (50+ test cases)
│   ├── test_data_generation.py   # Generation tests (30+ test cases)
│   └── test_main.py              # Integration tests
│
├── 📁 plots/                     # Generated visualizations (created on run)
│   ├── category_expenses.png
│   ├── monthly_expenses.png
│   ├── payment_mode_distribution.png
│   ├── savings_trend.png
│   └── weekday_weekend_comparison.png
│
└── 📊 Data Files  (created on run)
    ├── transactions.csv          # Raw transaction data
    └── summary.csv              # Analysis report
```

---

## 📊 Sample Output

### Console Output
```
============================================================
💼 FINANALYZER - Personal Finance Analyzer
============================================================
✓ Directories initialized
✓ Generated 150 synthetic transactions
✓ Cleaned data: 150 → 150 rows

🔍 Running Analysis...
────────────────────────────────────────────────────────────
✓ Analysis complete

📊 Generating Visualizations...
────────────────────────────────────────────────────────────
  📊 Plot saved: category_expenses.png
  📊 Plot saved: monthly_expenses.png
  📊 Plot saved: payment_mode_distribution.png
  📊 Plot saved: savings_trend.png
  📊 Plot saved: weekday_weekend_comparison.png
✓ All visualizations generated

💾 Exporting Results...
────────────────────────────────────────────────────────────
✅ Summary successfully exported to summary.csv

============================================================
📈 FINANCIAL ANALYSIS SUMMARY
============================================================
Total Transactions: 150
Date Range: 2024-03-19 to 2026-03-18

💰 INCOME & EXPENSE
  Total Income:        21,456.34
  Total Expenses:      16,289.47
  Total Savings:        5,166.87
  Savings Rate:           24.1%

📊 TOP CATEGORIES
  1. Rent            $5,000.00
  2. Transit          $1,234.56
  3. Food               $987.65
============================================================
```

### Generated Visualizations
- **category_expenses.png** - Bar chart of spending by category
- **monthly_expenses.png** - Line chart showing expense trends
- **payment_mode_distribution.png** - Pie chart of payment methods
- **savings_trend.png** - Bar chart of monthly savings
- **weekday_weekend_comparison.png** - Comparison of weekday vs weekend spending

### CSV Report
```
=== MONTHLY EXPENSES ===
Month,Amount
2024-03-31,1234.56
2024-04-30,1345.67
...

=== CATEGORY EXPENSES ===
Category,Amount
Rent,5000.00
Travel,2345.67
Food,1234.56
...

=== MONTHLY SAVINGS ===
Month,Savings
2024-03-31,2345.67
2024-04-30,3456.78
...

=== OVERALL SUMMARY ===
Total Income,21456.34
Total Expense,16289.47
Total Savings,5166.87
Savings Rate,24.1%
```

---

## 🧪 Testing

Run comprehensive unit tests:

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_analysis.py -v

# Run specific test
pytest tests/test_analysis.py::test_clean_data_removes_invalid_dates -v
```

**Test Coverage:**
- ✅ 50+ analysis function tests
- ✅ 30+ data generation tests
- ✅ Data cleaning and validation
- ✅ Calculation correctness
- ✅ File export functionality
- ✅ Edge cases and error handling

---

## 📝 Data Format

### Input CSV Format (for custom data)

```csv
Transaction_ID,Date,Category,Amount,Type,Payment_Mode
550e8400-e29b-41d4-a716-446655440000,2024-03-01,Food,45.50,Expense,Cash
550e8400-e29b-41d4-a716-446655440001,2024-03-02,Salary,3000.00,Income,Bank Transfer
```

**Required Columns:**
- `Date`: Transaction date (YYYY-MM-DD format)
- `Category`: Expense/income category (string)
- `Amount`: Transaction amount (numeric, positive)
- `Type`: Either "Expense" or "Income"
- `Payment_Mode`: Payment method used

**Optional Columns:**
- `Transaction_ID`: Unique identifier (UUID recommended)

### Output CSV Format

**summary.csv** contains:
- Monthly expense breakdown
- Category expense distribution
- Monthly savings trend
- Overall financial summary with savings rate

---

## 🎓 Learning Outcomes

This project demonstrates:

### Python Skills
- ✅ Object-oriented programming with classes and modules
- ✅ Pandas for data manipulation and aggregation
- ✅ NumPy for numerical operations
- ✅ Exception handling and error management
- ✅ File I/O operations (CSV, images)
- ✅ Command-line interface design (argparse)

### Data Science Skills
- ✅ Data cleaning and validation
- ✅ Exploratory Data Analysis (EDA)
- ✅ Time series analysis
- ✅ Statistical calculations and aggregations
- ✅ Data visualization with matplotlib, seaborn, plotly
- ✅ Report generation and export

### Software Engineering
- ✅ Modular code architecture
- ✅ Comprehensive documentation and docstrings
- ✅ Unit testing and test coverage
- ✅ Error handling and logging
- ✅ Version control best practices
- ✅ CI/CD ready structure

### Web Development
- ✅ Interactive dashboards with Streamlit
- ✅ Responsive UI design
- ✅ Data filtering and updates
- ✅ File upload handling

---

## 🔧 Configuration

### Customizing Analysis

Edit default parameters in `main.py`:

```python
# Change default transaction count
main(num_records=500)

# Use custom input file
main(input_csv="mydata.csv")

# Change summary output path
main(summary_path="analysis_report.csv")
```

### Customizing Visualizations

Modify chart styles in `analysis.py`:

```python
# Change color palette
colors = sns.color_palette("Set2")

# Adjust figure size
plt.figure(figsize=(14, 8))

# Change DPI for output
fig.savefig(path, dpi=600)
```

---

## 🐛 Troubleshooting

### "File not found: transactions.csv"
```bash
# Generate default data first
python main.py
```

### "ModuleNotFoundError: No module named 'pandas'"
```bash
# Install dependencies
pip install -r requirements.txt
```

### Streamlit won't start
```bash
# Update Streamlit
pip install --upgrade streamlit

# Run app with port specification
streamlit run app.py --server.port 8501
```

### Tests failing
```bash
# Ensure all dependencies are installed
pip install -r requirements.txt pytest

# Run tests with verbose output
pytest -v --tb=short
```

---

## 📚 API Documentation

### Main Functions

**data_generation.py**
- `generate_transactions(num_records)` - Generate synthetic data
- `save_transactions_to_csv(df, filepath)` - Export to CSV

**analysis.py**
- `clean_data(df)` - Data cleaning and validation
- `category_spending_distribution(df)` - Category analysis
- `monthly_savings_trend(df)` - Savings tracking
- `budget_recommendations(df)` - Generate alerts
- `export_summary_to_csv(df, filepath)` - Export report

**app.py**
- Streamlit dashboard with 5 interactive views
- File upload and data filtering
- Real-time visualizations

---

## 📈 Future Enhancements

- [ ] Advanced forecasting with ARIMA/Prophet
- [ ] Machine learning-based anomaly detection
- [ ] Mobile app using Flutter/React Native
- [ ] Cloud deployment (AWS/Azure/GCP)
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Multi-user support with authentication
- [ ] Email report scheduling
- [ ] Budget goal tracking
- [ ] Investment portfolio integration
- [ ] API endpoint creation

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📧 Contact & Support

- **Issues**: Open an issue on GitHub
- **Email**: your.email@example.com
- **LinkedIn**: [Your LinkedIn Profile]

---

## 🙏 Acknowledgments

- Built with [Pandas](https://pandas.pydata.org/) for data analysis
- Visualizations powered by [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/), and [Plotly](https://plotly.com/)
- Dashboard built with [Streamlit](https://streamlit.io/)
- Testing with [Pytest](https://pytest.org/)

---

## 📊 Project Statistics

- **Lines of Code**: 1500+
- **Test Coverage**: 80%+
- **Documentation**: Comprehensive
- **Python Version**: 3.8+
- **Last Updated**: March 2026

---

<div align="center">

**[⬆ back to top](#-finanalyzer---personal-finance-analyzer)**

Made with ❤️ for better financial awareness

</div>

