import csv
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun", "Other"]


def create_file_if_missing():
    """Create the CSV file with its heading if it does not exist."""
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all saved expenses from the CSV file."""
    create_file_if_missing()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expense(expense):
    """Add one expense row to the CSV file."""
    create_file_if_missing()
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


def get_valid_date():
    """Ask for a date in YYYY-MM-DD format and validate it."""
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date. Example of a valid date: 2026-11-30")


def get_valid_amount():
    """Ask for a positive amount."""
    while True:
        amount_text = input("Enter amount (Rs.): ").strip()
        try:
            amount = float(amount_text)
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return f"{amount:.2f}"
        except ValueError:
            print("Please enter a valid number, such as 120 or 120.50.")


def add_expense():
    print("\n--- Add New Expense ---")
    date = get_valid_date()

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").strip().title()
    if not category:
        category = "Other"

    description = input("Enter description: ").strip()
    if not description:
        description = "No description"

    amount = get_valid_amount()

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }
    save_expense(expense)
    print("Expense saved successfully!")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n{:<12} {:<14} {:<24} {:>12}".format(
        "Date", "Category", "Description", "Amount (Rs.)"))
    print("-" * 66)

    for item in expenses:
        print("{:<12} {:<14} {:<24} {:>12}".format(
            item["date"],
            item["category"][:14],
            item["description"][:24],
            item["amount"]
        ))


def view_all_expenses():
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses available to filter.")
        return

    print("\n1. Filter by category")
    print("2. Filter by month")
    choice = input("Choose filter: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        result = [item for item in expenses
                  if item["category"].lower() == category]
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
            result = [item for item in expenses
                      if item["date"][:7] == month]
        except ValueError:
            print("Invalid month. Use YYYY-MM, for example 2026-11.")
            return
    else:
        print("Invalid filter choice.")
        return

    display_expenses(result)


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses available for summary.")
        return

    totals = defaultdict(float)
    grand_total = 0.0
    biggest = None

    for item in expenses:
        amount = float(item["amount"])
        totals[item["category"]] += amount
        grand_total += amount
        if biggest is None or amount > float(biggest["amount"]):
            biggest = item

    print("\n--- Spending Summary ---")
    for category, total in sorted(totals.items()):
        print(f"{category:<15} Rs. {total:.2f}")

    print("-" * 30)
    print(f"Grand Total:     Rs. {grand_total:.2f}")
    print("Biggest Expense:")
    print(f"{biggest['description']} ({biggest['category']}) - "
          f"Rs. {float(biggest['amount']):.2f} on {biggest['date']}")


def main():
    create_file_if_missing()

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. View Summary")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()