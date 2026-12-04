expenses = {}

print("----- Travel Budget Planner -----")

budget = float(input("Enter your total budget: ₹"))

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Check Remaining Budget")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter expense category: ").title()
        amount = float(input("Enter amount: ₹"))

        if amount > 0:
            expenses[category] = expenses.get(category, 0) + amount
            print("Expense added successfully!")
        else:
            print("Invalid amount!")

    elif choice == "2":
        for category, amount in expenses.items():
            print(category, ": ₹", amount)

    elif choice == "3":
        total = sum(expenses.values())
        remaining = budget - total

        print("Total Spent: ₹", total)
        print("Remaining Budget: ₹", remaining)

        if remaining < 0:
            print("Budget exceeded!")

    elif choice == "4":
        print("Happy Journey!")
        break

    else:
        print("Invalid choice!")