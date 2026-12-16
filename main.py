#python
# Personal Expense Tracker

expenses = []
budget = 500

def add_expense():
    print("\n--- Add Expense ---")

    date = input("Enter date (13-12-2026): ")
    category = input("Enter category (Food/Travel/Shopping): ")
    amount = float(input("Enter expense amount: "))
    description = input("Enter description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


def view_expenses():
    print("\n--- View Expenses ---")

    if len(expenses) == 0:
        print("No expenses found.")

    else:
        for expense in expenses:
            print("----------------------")
            print("Date:", expense["date"])
            print("Category:", expense["category"])
            print("Amount:", expense["amount"])
            print("Description:", expense["description"])


def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses:", total)


def budget_check():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nToday's Budget:", budget)
    print("Total Expenses:", total)

    if total > budget:
        print("You have exceeded your budget!")

    elif total >= 450:
        print("You are near your budget!")

    else:
        print("Your budget is under control!")


while True:

    print("\n==============================")
    print("   PERSONAL EXPENSE TRACKER")
    print("==============================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Budget Check")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        budget_check()

    elif choice == "5":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")    
        print("PERSONAL EXPENSE TRACKER - VERSION 2.0")    
food = int(input("Enter food expense: "))
travel = int(input("Enter travel expense: "))
shopping = int(input("Enter shopping expense: "))

expenses = [food, travel, shopping]

print("All Expenses:", expenses)

total = sum(expenses)

print("Total Expenses:", total)