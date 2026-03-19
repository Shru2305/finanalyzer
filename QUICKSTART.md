# 🚀 Finanalyzer - Quick Start Guide

## ⚡ 5-Minute Quickstart

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Analysis
```bash
python main.py
```

That's it! You'll get:
- 150 synthetic transactions generated
- Complete financial analysis
- 5 professional visualizations
- Detailed CSV report
- All in ~5 seconds

### Step 3: View Results
- **CSV Report**: Open `summary.csv` in Excel/spreadsheet
- **Visualizations**: Check `plots/` folder for PNG charts
- **Dashboard**: Run `streamlit run app.py` for interactive view

---

## 📊 Sample Output

```
Total Transactions: 150
Total Income: $757,571.82
Total Expenses: $265,290.26
Total Savings: $492,281.56
Savings Rate: 65.0%

Top Categories:
1. Rent: $149,384.99 (56.3%)
2. Shopping: $37,297.93 (14.0%)
3. Healthcare: $34,814.21 (13.1%)
```

---

## 🎮 Interactive Dashboard

```bash
streamlit run app.py
```

Features:
- 📊 Dashboard overview with KPIs
- 📈 Detailed analytics & breakdowns
- 💰 Budget analysis with recommendations
- 📋 Filterable transaction history
- 📥 Download data as CSV

---

## 📝 Using Your Own Data

```bash
python main.py --input mydata.csv
```

Your CSV needs:
- `Date` (YYYY-MM-DD)
- `Category` (e.g., Food, Travel)
- `Amount` (numeric)
- `Type` (Expense or Income)
- `Payment_Mode` (e.g., Cash, Card)

---

## 🎛️ Command-Line Options

```bash
# Generate 500 transactions
python main.py --records 500

# Analyze custom file
python main.py --input finances.csv

# Skip visualizations (faster)
python main.py --skip-viz

# Custom output file
python main.py --output report.csv

# All options together
python main.py --records 200 --input data.csv --output analysis.csv
```

---

## 🧪 Run Tests

```bash
# All tests
pytest tests/ -v

# Specific test file
pytest tests/test_analysis.py -v

# With coverage
pytest --cov=. --cov-report=html
```

---

## 📁 Generated Files

**After running `python main.py`:**

```
transactions.csv          ← Raw transaction data
summary.csv              ← Analysis report
plots/
  ├── category_expenses.png
  ├── monthly_expenses.png
  ├── payment_mode_distribution.png
  ├── savings_trend.png
  └── weekday_weekend_comparison.png
```

---

## 💡 Common Tasks

### Task: Analyze yearly data with more detail
```bash
python main.py --records 500
```

### Task: Upload your personal finances
```bash
# Use dashboard: streamlit run app.py
# Then upload your CSV file in the sidebar
```

### Task: Get a quick overview
```bash
python main.py --skip-viz
```
(Runs faster, skips chart generation)

### Task: Export filtered data
```bash
# Use dashboard to filter, then download CSV
streamlit run app.py
```

---

## ✅ Verification Checklist

After running `python main.py`, verify:

- [ ] `transactions.csv` created (~12 KB)
- [ ] `summary.csv` created (~2 KB)
- [ ] `plots/` folder contains 5 PNG files
- [ ] Console shows ✅ success messages
- [ ] No error messages

✅ All good? Your analysis is complete!

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "File not found" | Run `python main.py` first to generate data |
| "ModuleNotFoundError" | Run `pip install -r requirements.txt` |
| "Streamlit not found" | Run `pip install streamlit` |
| Slow performance | Add `--skip-viz` flag |
| Tests fail | Ensure all dependencies installed |

---

## 📖 Documentation

- **Full Guide**: Read `README.md`
- **Project Status**: Check `PROJECT_COMPLETION.md`
- **Test Details**: Run `pytest tests/ -v`
- **Code Examples**: See main modules

---

## 🎯 What's Included

✅ Synthetic data generation  
✅ Data cleaning & validation  
✅ 8+ analysis functions  
✅ 5 professional visualizations  
✅ Interactive dashboard  
✅ CSV export & reporting  
✅ 43+ unit tests  
✅ Complete documentation  

---

## Next Steps

1. ✅ Run `python main.py` - generates everything
2. ✅ Review `summary.csv` - read the analysis report
3. ✅ Check `plots/` - view visualizations
4. ✅ Try `streamlit run app.py` - explore dashboard
5. ✅ Run `pytest tests/ -v` - verify quality

---

<div align="center">

**Ready to analyze finances?**

```bash
python main.py
```

That's all you need!

</div>
