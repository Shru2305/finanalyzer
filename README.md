# 📊 Personal Finance Spending Pattern Analyzer

A polished Python project designed to synthesize, analyze and visualize personal financial transactions. Ideal for learning data science concepts and showcasing an interactive dashboard in a portfolio or on GitHub.

---

## 🔍 Project Overview

This repository contains tools to generate a synthetic set of income/expense records, clean them, perform exploratory analysis, and display insights through both a command‑line script and a modern Streamlit dashboard. The goal is to help users understand their spending patterns and identify opportunities to save.

---

## ✨ Features

- Synthetic dataset generation (1 000 records)
- Data cleaning and validation
- Monthly and category breakdowns
- Payment mode statistics
- Weekend vs weekday comparisons
- Budget alerts when any category >30% of expenses
- Exportable CSV summaries
- Interactive Streamlit dashboard with filters and KPIs
- Downloadable filtered data and top‑transaction table

---

## 🧰 Tech Stack

- **Language:** Python 3
- **Libraries:** pandas, numpy, matplotlib, seaborn, plotly, streamlit
- **CLI:** argparse

---

## 🗂 Project Structure

```
finanalyzer/
│
├── app.py               # Streamlit dashboard application
├── data_generation.py   # synthetic dataset creation
├── analysis.py          # cleaning, EDA, visualizations, insights
├── main.py              # CLI orchestration script
├── requirements.txt     # Python dependencies
├── .gitignore           # files to exclude from git
└── README.md            # this documentation
```

Generated artifacts (`plots/`, `transactions.csv`, etc.) are excluded via `.gitignore`.

---

## 🚀 How to Run

### Running Unit Tests

To execute the automated test suite make sure `pytest` is installed (included in the requirements) and run:

```bash
pytest
```

### Command‑Line Version

```bash
python main.py --output summary.csv
```  

You can tailor data generation or use your own file:

```bash
# generate custom number of synthetic records
python main.py -n 500 --output summary.csv

# analyze an existing CSV instead of generating data
python main.py -i transactions.csv --output summary.csv
```

- When `-i/--input` is provided the script reads the given CSV and skips synthetic generation.
- `-n/--records` controls how many random records are created when no input file is supplied.
- A `transactions.csv` raw dataset is still written whenever synthetic data is generated.
- Plots are saved under `plots/` and key insights are printed.
- Aggregated summaries go to the specified output file.

### Streamlit Dashboard

```bash
streamlit run app.py
```

- Interactive filters (date range, category, payment mode, type).
- KPI metrics, charts, tables, and data download button.
- Light/dark theme toggle.

---

## 📸 Sample Screenshots

![Dashboard screenshot](https://via.placeholder.com/800x400.png?text=Dashboard+View)

![Charts example](https://via.placeholder.com/800x400.png?text=Plotly+Chart)

Replace the above links with real images after deployment or screenshot capture.

---

## 🔮 Future Improvements

- Import real user transaction files (CSV, Excel)
- Add additional filters (merchant, tags)
- Build a web API or deploy to Streamlit Sharing/Heroku
- Unit tests and CI pipeline
- Real‑time data ingestion or notification system

---

This project is clean, documented and ready for public GitHub publication. Feel free to fork and expand it!

