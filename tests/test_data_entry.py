import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import data_entry


def feed(monkeypatch, answers):
    """Make input() return the given answers one by one."""
    it = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(it))


def test_get_amount_valid(monkeypatch):
    feed(monkeypatch, ["25.5"])
    assert data_entry.get_amount() == 25.5


def test_get_amount_rejects_zero_negative_and_text(monkeypatch):
    feed(monkeypatch, ["0", "-5", "abc", "10"])
    assert data_entry.get_amount() == 10.0


def test_get_category_accepts_i_and_e(monkeypatch):
    feed(monkeypatch, [" i "])
    assert data_entry.get_category() == "Income"
    feed(monkeypatch, ["E"])
    assert data_entry.get_category() == "Expense"


def test_get_category_retries_on_invalid(monkeypatch):
    feed(monkeypatch, ["x", "E"])
    assert data_entry.get_category() == "Expense"


def test_get_date_valid(monkeypatch):
    feed(monkeypatch, ["05-11-2026"])
    assert data_entry.get_date("date: ") == "05-11-2026"


def test_get_date_retries_on_bad_format(monkeypatch):
    feed(monkeypatch, ["2026-11-05", "05-11-2026"])
    assert data_entry.get_date("date: ") == "05-11-2026"


def test_get_date_default_is_today(monkeypatch):
    feed(monkeypatch, [""])
    expected = data_entry.datetime.today().strftime(data_entry.date_format)
    assert data_entry.get_date("date: ", allow_default=True) == expected
