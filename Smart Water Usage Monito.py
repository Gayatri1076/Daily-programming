water_usage = {}

while True:
    print("\n--- WATER USAGE MONITOR ---")
    print("1. Add Water Usage")
    print("2. View Usage")
    print("3. Total Water Consumption")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        place = input("Enter place: ").title()
        litres = float(input("Enter water used (litres): "))

        if litres > 0:
            water_usage[place] = water_usage.get(place, 0) + litres
            print("Water usage recorded!")
        else:
            print("Enter a valid quantity!")

    elif choice == "2":
        for place, litres in water_usage.items():
            print(place, ":", litres, "litres")

    elif choice == "3":
        total = sum(water_usage.values())
        print("Total Water Used:", total, "litres")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")