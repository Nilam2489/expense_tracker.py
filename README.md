# Personal Expense Tracker with CSV

## Project 03 – Python Programming (InternCircle)

A beginner-friendly, menu-driven Python program to record daily expenses, store them in a CSV file, filter records, and calculate spending summaries.

## Features
- Add a new expense with date, category, description, and amount.
- View all saved expenses.
- Filter expenses by category or month.
- View category-wise totals, grand total, and biggest single expense.
- Store data in `expenses.csv`, so records remain available after closing the program.
- Validate dates and positive numeric amounts.

## Requirements
- Python 3.10 or newer
- No external packages are required. The project uses Python's built-in `csv`, `datetime`, and `collections` modules.

## Files
- `expense_tracker.py` – main Python program.
- `expenses.csv` – sample expense data (10 made-up records).
- `Project_Report.docx` – project explanation and report.

## How to Run
1. Download or clone this project folder.
2. Open the folder in VS Code or a terminal.
3. Run:

   ```bash
   python expense_tracker.py
   ```

   On some Windows computers, use:

   ```bash
   py expense_tracker.py
   ```

4. Select an option from the menu:
   - 1 to add an expense
   - 2 to view all expenses
   - 3 to filter expenses
   - 4 to view the summary
   - 5 to quit

The program creates `expenses.csv` automatically if it is missing. New expenses are appended to the file.

## CSV Format
The CSV file uses these columns:

`date,category,description,amount`

Example:

`2026-11-30,Food,Lunch,120.00`

Dates must use `YYYY-MM-DD`. Month filters use `YYYY-MM`.

## Testing
The included CSV contains 10 fictional sample records across October and November 2026. You can open it in Excel, LibreOffice Calc, or Google Sheets.

## Note
All sample entries are fictional. Do not enter real bank account details or other sensitive financial information.
