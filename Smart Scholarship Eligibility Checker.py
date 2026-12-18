students = []

while True:
    print("\n--- SCHOLARSHIP CHECKER ---")
    print("1. Add Student")
    print("2. Check Eligibility")
    print("3. View Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = float(input("Enter percentage: "))
        income = float(input("Enter annual family income: "))

        if 0 <= marks <= 100 and income >= 0:
            students.append({
                "name": name,
                "marks": marks,
                "income": income
            })
            print("Student registered!")
        else:
            print("Invalid information!")

    elif choice == "2":
        name = input("Enter student name: ")

        found = False

        for student in students:
            if student["name"].lower() == name.lower():
                found = True

                if student["marks"] >= 75 and student["income"] <= 250000:
                    print("Eligible for this sample scholarship!")
                else:
                    print("Not eligible under sample criteria.")

        if not found:
            print("Student not found!")

    elif choice == "3":
        for student in students:
            print(student)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")