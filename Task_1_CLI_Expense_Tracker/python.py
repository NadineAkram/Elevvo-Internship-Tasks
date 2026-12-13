
import json
import os
from datetime import datetime

# File used to store expenses
FILE_NAME = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        print("Warning: The JSON file does not contain a list.")
        return []

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read expenses.json.")
        return []


def save_expenses(expenses):
    """Save expenses to the JSON file."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)

        print("Expenses saved successfully!")

    except OSError as error:
        print(f"Error saving expenses: {error}")


def add_expense(expenses):
    """Add a new expense."""

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than zero!")

        except ValueError:
            print("Please enter a valid number!")

    while True:
        category = input("Enter category: ").strip()

        if category:
            break

        print("Category cannot be empty!")

    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")

    expense = {
        "amount": amount,
        "category": category,
        "date": date_text
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses(expenses):
    """Display all expenses."""

    if not expenses:
        print("No expenses found!")
        return

    print("\n===== YOUR EXPENSES =====")

    for number, expense in enumerate(expenses, start=1):

        print(f"Expense {number}")
        print(f"Amount: {expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Date: {expense['date']}")
        print("------------------------")


def monthly_summary(expenses):
    """Display monthly expense summary."""

    while True:
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
            break

        except ValueError:
            print("Invalid month! Use YYYY-MM.")

    monthly_expenses = []

    for expense in expenses:

        if expense["date"].startswith(month):
            monthly_expenses.append(expense)

    if len(monthly_expenses) == 0:
        print(f"No expenses found for {month}.")
        return

    total = sum(
        expense["amount"] for expense in monthly_expenses
    )

    category_totals = {}

    for expense in monthly_expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = []

        category_totals[category].append(amount)

    print("\n===== MONTHLY EXPENSE SUMMARY =====")

    print(f"Month: {month}")
    print(f"Number of expenses: {len(monthly_expenses)}")
    print(f"Total expenses: {total:.2f}")

    print("\nAverage per category:")

    for category, amounts in category_totals.items():

        average = sum(amounts) / len(amounts)
        category_total = sum(amounts)

        print(
            f"{category}: Total = {category_total:.2f}, "
            f"Average = {average:.2f}"
        )

    highest_category = max(
        category_totals,
        key=lambda category: sum(category_totals[category])
    )

    print(f"\nHighest spending category: {highest_category}")


def main():
    """Main program menu."""

    expenses = load_expenses()

    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Save Expenses")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            save_expenses(expenses)

        elif choice == "4":
            monthly_summary(expenses)

        elif choice == "5":
            save_expenses(expenses)
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
