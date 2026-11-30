habits = {}

while True:
    print("\n--- Habit Tracker ---")
    print("1. Add Habit")
    print("2. Mark Habit Completed")
    print("3. View Habits")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        habit = input("Enter habit name: ").title()

        if habit not in habits:
            habits[habit] = False
            print("Habit added successfully!")
        else:
            print("Habit already exists!")

    elif choice == "2":
        habit = input("Enter habit name: ").title()

        if habit in habits:
            habits[habit] = True
            print("Habit completed!")
        else:
            print("Habit not found!")

    elif choice == "3":
        for habit, status in habits.items():
            print(habit, ":", "Completed" if status else "Pending")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")