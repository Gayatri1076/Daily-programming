events = {
    "Music Concert": {"price": 500, "seats": 20},
    "Tech Seminar": {"price": 300, "seats": 15},
    "Art Exhibition": {"price": 200, "seats": 10}
}

while True:
    print("\n--- EVENT BOOKING SYSTEM ---")
    print("1. View Events")
    print("2. Book Tickets")
    print("3. View Bookings")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for name, details in events.items():
            print(name, "- ₹", details["price"],
                  "- Seats:", details["seats"])

    elif choice == "2":
        name = input("Enter event name: ").title()

        if name in events:
            quantity = int(input("Enter number of tickets: "))

            if 0 < quantity <= events[name]["seats"]:
                total = quantity * events[name]["price"]
                events[name]["seats"] -= quantity

                print("Booking successful!")
                print("Total Amount: ₹", total)

            else:
                print("Tickets not available!")

        else:
            print("Event not found!")

    elif choice == "3":
        print("Remaining Seats:")
        for name, details in events.items():
            print(name, ":", details["seats"])

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")