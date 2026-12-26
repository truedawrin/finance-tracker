import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from main import CSV


def test_initialize_creates_file_with_headers(tmp_path, monkeypatch):
    monkeypatch.setattr(CSV, "CSV_FILE", str(tmp_path / "data.csv"))
    CSV.inittialize_csv()
    df = pd.read_csv(CSV.CSV_FILE)
    assert list(df.columns) == CSV.COLUMNS


def test_add_entry_then_filter_and_totals(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(CSV, "CSV_FILE", str(tmp_path / "data.csv"))
    CSV.inittialize_csv()
    CSV.add_entry("01-11-2026", 100.0, "Income", "test income")
    CSV.add_entry("02-11-2026", 40.0, "Expense", "test expense")
    CSV.add_entry("20-12-2026", 999.0, "Expense", "outside range")

    df = CSV.get_transactions("01-11-2026", "30-11-2026")
    out = capsys.readouterr().out

    assert len(df) == 2
    assert "Total Income: $100.00" in out
    assert "Total Expenses: $40.00" in out
    assert "Net Savings: $60.00" in out


def test_empty_range_returns_none(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(CSV, "CSV_FILE", str(tmp_path / "data.csv"))
    CSV.inittialize_csv()
    assert CSV.get_transactions("01-01-2026", "31-01-2026") is None
    assert "No transaction found" in capsys.readouterr().out
