print("===== Package Delivery Tracker =====")

packages = {}

while True:
    print("\n1. Add Package")
    print("2. Update Delivery Status")
    print("3. Track Package")
    print("4. Show All Packages")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        tracking_id = input("Enter tracking ID: ")

        if tracking_id in packages:
            print("Tracking ID already exists!")
        else:
            name = input("Enter receiver name: ")
            packages[tracking_id] = {
                "receiver": name,
                "status": "Dispatched"
            }
            print("Package added successfully!")

    elif choice == "2":
        tracking_id = input("Enter tracking ID: ")

        if tracking_id in packages:
            print("1. In Transit")
            print("2. Out for Delivery")
            print("3. Delivered")

            status_choice = input("Select status: ")

            statuses = {
                "1": "In Transit",
                "2": "Out for Delivery",
                "3": "Delivered"
            }

            if status_choice in statuses:
                packages[tracking_id]["status"] = statuses[status_choice]
                print("Status updated!")
            else:
                print("Invalid status!")
        else:
            print("Package not found!")

    elif choice == "3":
        tracking_id = input("Enter tracking ID: ")

        if tracking_id in packages:
            print("\nReceiver:", packages[tracking_id]["receiver"])
            print("Status:", packages[tracking_id]["status"])
        else:
            print("Package not found!")

    elif choice == "4":
        for tracking_id, details in packages.items():
            print("\nTracking ID:", tracking_id)
            print("Receiver:", details["receiver"])
            print("Status:", details["status"])

        if not packages:
            print("No packages available.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")