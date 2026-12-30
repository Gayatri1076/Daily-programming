print("===== Library Seat Booking =====")

total_seats = 10
booked_seats = {}

while True:
    print("\n1. View Available Seats")
    print("2. Book a Seat")
    print("3. Cancel Booking")
    print("4. Show Bookings")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        available = total_seats - len(booked_seats)
        print("Available Seats:", available)

        for seat in range(1, total_seats + 1):
            if seat in booked_seats:
                print("Seat", seat, "- Booked")
            else:
                print("Seat", seat, "- Available")

    elif choice == "2":
        seat = int(input("Enter seat number: "))

        if seat < 1 or seat > total_seats:
            print("Invalid seat number!")
        elif seat in booked_seats:
            print("Seat already booked!")
        else:
            name = input("Enter student name: ")
            booked_seats[seat] = name
            print("Seat booked successfully!")

    elif choice == "3":
        seat = int(input("Enter seat number: "))

        if seat in booked_seats:
            del booked_seats[seat]
            print("Booking cancelled!")
        else:
            print("This seat is not booked.")

    elif choice == "4":
        if booked_seats:
            for seat, name in booked_seats.items():
                print("Seat:", seat, "| Student:", name)
        else:
            print("No bookings available.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")