print("===== Blood Bank Inventory =====")

blood_stock = {
    "A+": 10,
    "A-": 5,
    "B+": 8,
    "B-": 4,
    "AB+": 6,
    "AB-": 3,
    "O+": 12,
    "O-": 7
}

while True:
    print("\n1. View Blood Stock")
    print("2. Add Blood Units")
    print("3. Check Blood Availability")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n===== Available Stock =====")
        for group, units in blood_stock.items():
            print(group, ":", units, "units")

    elif choice == "2":
        group = input("Enter blood group: ").upper()

        if group in blood_stock:
            units = int(input("Enter units to add: "))

            if units > 0:
                blood_stock[group] += units
                print("Stock updated successfully!")
            else:
                print("Enter a positive number!")
        else:
            print("Invalid blood group!")

    elif choice == "3":
        group = input("Enter required blood group: ").upper()

        if group in blood_stock:
            print("Available Units:", blood_stock[group])
        else:
            print("Invalid blood group!")

    elif choice == "4":
        print("Blood Bank System Closed.")
        break

    else:
        print("Invalid choice!")