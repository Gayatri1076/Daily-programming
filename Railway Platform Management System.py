platforms = {
    1: None,
    2: None,
    3: None,
    4: None
}

while True:
    print("\n--- RAILWAY PLATFORM SYSTEM ---")
    print("1. View Platforms")
    print("2. Assign Train")
    print("3. Release Platform")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for platform, train in platforms.items():
            status = train if train else "Available"
            print("Platform", platform, ":", status)

    elif choice == "2":
        number = int(input("Enter platform number: "))
        train = input("Enter train name: ")

        if number in platforms:
            if platforms[number] is None:
                platforms[number] = train
                print("Platform assigned successfully!")
            else:
                print("Platform already occupied!")
        else:
            print("Invalid platform!")

    elif choice == "3":
        number = int(input("Enter platform number: "))

        if number in platforms and platforms[number] is not None:
            platforms[number] = None
            print("Platform released successfully!")
        else:
            print("Platform is already available!")

    elif choice == "4":
        print("System closed!")
        break

    else:
        print("Invalid choice!")