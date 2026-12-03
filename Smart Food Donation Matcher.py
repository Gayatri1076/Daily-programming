donations = []

while True:
    print("\n--- Food Donation System ---")
    print("1. Add Food Donation")
    print("2. View Donations")
    print("3. Search Food")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        food = input("Enter food name: ").title()
        quantity = int(input("Enter quantity: "))
        location = input("Enter location: ").title()

        if quantity > 0:
            donations.append({
                "food": food,
                "quantity": quantity,
                "location": location
            })
            print("Donation added successfully!")
        else:
            print("Invalid quantity!")

    elif choice == "2":
        for item in donations:
            print(item)

    elif choice == "3":
        search = input("Enter food name: ").title()

        found = False

        for item in donations:
            if item["food"] == search:
                print("Food:", item["food"])
                print("Quantity:", item["quantity"])
                print("Location:", item["location"])
                found = True

        if not found:
            print("Food not available!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")