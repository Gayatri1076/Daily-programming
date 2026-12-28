print("===== Hospital Token Manager =====")

patients = []
token = 100

while True:
    print("\n1. Add Patient")
    print("2. Call Next Patient")
    print("3. Show Waiting List")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter patient name: ")

        patients.append((token, name))

        print("Token Generated:", token)
        token += 1

    elif choice == "2":
        if patients:
            current = patients.pop(0)
            print("Now Serving:", current[0])
            print("Patient Name:", current[1])
        else:
            print("No patients waiting.")

    elif choice == "3":
        if patients:
            print("\nWaiting Patients:")
            for number, name in patients:
                print("Token:", number, "| Name:", name)
        else:
            print("Waiting list is empty.")

    elif choice == "4":
        print("Hospital Queue Closed.")
        break

    else:
        print("Invalid choice!")