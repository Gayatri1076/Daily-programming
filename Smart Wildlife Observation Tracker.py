observations = []

while True:
    print("\n--- WILDLIFE TRACKER ---")
    print("1. Add Observation")
    print("2. Search Animal")
    print("3. View All Observations")
    print("4. Count Observations")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        animal = input("Enter animal name: ").title()
        location = input("Enter location: ").title()
        count = int(input("Enter number observed: "))

        if count > 0:
            observations.append({
                "animal": animal,
                "location": location,
                "count": count
            })
            print("Observation recorded!")
        else:
            print("Invalid count!")

    elif choice == "2":
        search = input("Enter animal name: ").title()
        found = False

        for item in observations:
            if item["animal"] == search:
                print(item)
                found = True

        if not found:
            print("No observation found!")

    elif choice == "3":
        for item in observations:
            print(item)

    elif choice == "4":
        total = sum(item["count"] for item in observations)
        print("Total Animals Observed:", total)

    elif choice == "5":
        print("Tracker closed!")
        break

    else:
        print("Invalid choice!")