
import csv
import os

transactions = []
FILE_NAME = "transactions.csv"

def save_transactions():
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["type", "amount", "category"]
        )

        writer.writeheader()
        writer.writerows(transactions)


def load_transactions():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                transactions.append(row)
def add_transaction(transaction_type):
    try:
        amount = float(input("Enter amount (£): "))

        if amount <= 0:
            print("Amount must be positive.")
            return

        category = input("Enter category: ")

        transaction = {
            "type": transaction_type,
            "amount": amount,
            "category": category
        }

        transactions.append(transaction)
        save_transactions()
        print("Transaction added successfully!")

    except ValueError:
        print("Please enter a valid number.")


def view_summary():
    income = 0
    expenses = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            income += transaction["amount"]
        else:
            expenses += transaction["amount"]

    balance = income - expenses

    print("\n--- Financial Summary ---")
    print(f"Total income: £{income:.2f}")
    print(f"Total expenses: £{expenses:.2f}")
    print(f"Remaining balance: £{balance:.2f}")


def view_transactions():
    if not transactions:
        print("No transactions recorded.")
        return

    print("\n--- Transactions ---")

    for transaction in transactions:
        print(
            f"{transaction['type'].title()} | "
            f"{transaction['category']} | "
            f"£{transaction['amount']:.2f}"
        )


def spending_breakdown():
    categories = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            amount = transaction["amount"]

            categories[category] = (
                categories.get(category, 0) + amount
            )

    print("\n--- Spending Breakdown ---")

    for category, amount in categories.items():
        print(f"{category}: £{amount:.2f}")

load_transactions()
while True:
    print("\n=== Personal Finance Tracker ===")
    print("1. Add income")
    print("2. Add expense")
    print("3. View transactions")
    print("4. View financial summary")
    print("5. View spending breakdown")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_transaction("income")
    elif choice == "2":
        add_transaction("expense")
    elif choice == "3":
        view_transactions()
    elif choice == "4":
        view_summary()
    elif choice == "5":
        spending_breakdown()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
