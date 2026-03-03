import sys
import pandas as pd
import os
import tempfile
from main import parse_args, main


def test_parse_args_defaults(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["main.py"])
    args = parse_args()
    assert args.output == "summary.csv"
    assert args.input is None
    assert args.records == 1000


def test_parse_args_with_values(monkeypatch):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "--output",
            "out.csv",
            "--input",
            "data.csv",
            "--records",
            "50",
        ],
    )
    args = parse_args()
    assert args.output == "out.csv"
    assert args.input == "data.csv"
    assert args.records == 50


def test_main_with_synthetic(tmp_path, monkeypatch, capsys):
    # call main with a small number of records and custom output
    out = tmp_path / "summary_test.csv"
    main(output_csv=str(out), input_csv=None, num_records=5)
    captured = capsys.readouterr().out
    assert "Generating synthetic transaction data" in captured
    assert out.exists()


def test_main_with_input_file(tmp_path, monkeypatch, capsys):
    # create a small CSV
    df = pd.DataFrame({
        "Transaction_ID": ["1"],
        "Date": ["2025-01-01"],
        "Category": ["Food"],
        "Payment_Mode": ["Cash"],
        "Amount": [100],
        "Type": ["Expense"],
    })
    input_file = tmp_path / "inp.csv"
    df.to_csv(input_file, index=False)
    out = tmp_path / "summary_inp.csv"
    main(output_csv=str(out), input_csv=str(input_file), num_records=0)
    captured = capsys.readouterr().out
    assert "Loading transaction data" in captured
    assert out.exists()
