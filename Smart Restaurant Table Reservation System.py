tables = {
    1: None,
    2: None,
    3: None,
    4: None,
    5: None
}

while True:
    print("\n--- RESTAURANT RESERVATION ---")
    print("1. View Tables")
    print("2. Book Table")
    print("3. Cancel Booking")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for number, customer in tables.items():
            status = customer if customer else "Available"
            print("Table", number, ":", status)

    elif choice == "2":
        number = int(input("Enter table number: "))
        name = input("Enter customer name: ")

        if number in tables:
            if tables[number] is None:
                tables[number] = name
                print("Table booked successfully!")
            else:
                print("Table already booked!")
        else:
            print("Invalid table number!")

    elif choice == "3":
        number = int(input("Enter table number: "))

        if number in tables and tables[number] is not None:
            tables[number] = None
            print("Booking cancelled!")
        else:
            print("No booking found!")

    elif choice == "4":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice!")