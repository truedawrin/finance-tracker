# 💰 Finance Tracker

![tests](https://github.com/truedawrin/finance-tracker/actions/workflows/tests.yml/badge.svg)
![python](https://img.shields.io/badge/python-3.9%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

A command-line personal finance tracker written in Python. It records income and expenses in a local CSV file, summarizes any date range, and plots income against expenses over time.

I built this to practice Python fundamentals: functions, classes, input validation, file I/O, and data analysis with pandas. It is part of my self-taught path toward cybersecurity, so the [security considerations](#-security-considerations) section below treats it the way I would treat any tool that handles personal data.


![menu](docs/menu.png)
![plot](docs/plot.png)


## ✨ Features

- Add a transaction with a date (or press Enter for today), amount, category and optional description
- Input validation: dates must be `dd-mm-yyyy`, amounts must be numbers greater than 0, categories must be `I` or `E`
- View all transactions in a date range, with total income, total expenses and net savings
- Optional plot of daily income vs daily expenses (matplotlib)
- All data stays in a local CSV file; no network access, no accounts

## 🧰 Tech

| Part | Tool |
| --- | --- |
| Language | Python 3.9+ |
| Data handling | pandas, csv |
| Plotting | matplotlib |
| Tests | pytest, GitHub Actions |

## 🚀 Quick start

```bash
git clone https://github.com/truedawrin/finance-tracker.git
cd finance-tracker
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Want to try it with fake data first? Copy the sample file, then choose option 2 and use the range `01-11-2026` to `30-11-2026`:

```bash
cp data/sample_finance_data.csv finance_data.csv
```

## 🖥️ Usage

```text
1. Add a new transaction
2. View transactions and summary within a date range
3. Exit
Enter your choice (1-3):
```

**Add a transaction (option 1)**

```text
Enter the date of the transaction (dd-mm-yyyy) or click ENTER for today's date:
Enter the amount: 45.50
Enter the category ('I'= Income or 'E'= Expense): E
Enter a description (optional): Groceries
Entry added sucessfully
```

**View a range (option 2)** prints the matching rows and a summary:

```text
Summary
Total Income: $1775.00
Total Expenses: $322.75
Net Savings: $1452.25
```

You are then asked whether to show the plot.

## 🗂️ Project structure

```text
finance-tracker/
├── main.py                      # menu, CSV class, summary and plot
├── data_entry.py                # validated input helpers
├── data/
│   └── sample_finance_data.csv  # fake data for demos
├── tests/
│   ├── test_data_entry.py
│   └── test_csv.py
├── .github/workflows/tests.yml  # runs pytest on every push
├── requirements.txt
├── requirements-dev.txt
├── .gitignore                   # keeps real finance_data.csv out of git
└── LICENSE
```

## 🧠 How it works

1. `data_entry.py` asks the user for each value and re-prompts until it is valid.
2. `CSV.add_entry()` appends one row to `finance_data.csv` (created with headers on first use).
3. `CSV.get_transactions()` loads the file with pandas, filters by date range, prints the rows and totals.
4. `plot_transactions()` resamples income and expenses by day and draws two lines.

Data format (`dd-mm-yyyy` dates):

```csv
date,amount,category,description
01-11-2026,1500.0,Income,Sample salary
03-11-2026,45.5,Expense,Groceries
```

## 🧪 Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover input validation (including retry on bad input), creating the CSV, filtering by date range and the summary totals.

## 🔐 Security considerations

Even a small tool handles sensitive personal data, so I looked at it as a defender would:

- **Data stays local.** There is no network code. The real `finance_data.csv` is listed in `.gitignore` so it is never pushed; only fake sample data is in the repo.
- **Input validation.** Dates, amounts and categories are validated before they are written.
- **Known weakness: CSV formula injection.** The description is written as typed. If it starts with `=`, `+`, `-` or `@`, Excel or LibreOffice may treat it as a formula when the file is opened. Planned fix: prefix such values with a single quote before saving.
- **No encryption at rest.** The CSV is plain text. Use full-disk encryption, or add file encryption as a future feature.

## ⚠️ Known limitations and roadmap

- [ ] Choosing the plot when a date range has no transactions can crash, because there is nothing to plot
- [ ] Reject a start date that is later than the end date
- [ ] Replace the recursive retry in the input helpers with loops
- [ ] Fix typos (`inittialize_csv`, a few messages)
- [ ] Make the data file path and currency configurable
- [ ] Edit and delete transactions
- [ ] Monthly category reports
- [ ] Sanitize descriptions against CSV formula injection
- [ ] Optional encryption of the data file

## 📚 What I learned

- Structuring a program into a data-entry module and a storage/analysis class
- Validating user input safely and re-prompting on errors
- Filtering and summarizing data with pandas and resampling time series
- Writing pytest tests that fake `input()` and use temporary files
- Thinking about privacy and data handling, not just features

## 📄 License

MIT. See [LICENSE](LICENSE).
