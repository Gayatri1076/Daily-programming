plants = {}

while True:
    print("\n--- PLANT GROWTH MONITOR ---")
    print("1. Add Plant")
    print("2. Update Plant Height")
    print("3. View Plant Growth")
    print("4. Show Tallest Plant")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter plant name: ").title()
        height = float(input("Enter height in cm: "))

        if height > 0:
            plants[name] = height
            print("Plant added successfully!")
        else:
            print("Invalid height!")

    elif choice == "2":
        name = input("Enter plant name: ").title()

        if name in plants:
            height = float(input("Enter new height: "))

            if height > 0:
                plants[name] = height
                print("Height updated!")
            else:
                print("Invalid height!")
        else:
            print("Plant not found!")

    elif choice == "3":
        for name, height in plants.items():
            print(name, ":", height, "cm")

    elif choice == "4":
        if plants:
            tallest = max(plants, key=plants.get)
            print("Tallest Plant:", tallest)
            print("Height:", plants[tallest], "cm")
        else:
            print("No plants recorded!")

    elif choice == "5":
        print("Monitoring completed!")
        break

    else:
        print("Invalid choice!")