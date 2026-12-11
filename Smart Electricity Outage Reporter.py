complaints = []

while True:
    print("\n--- ELECTRICITY OUTAGE REPORTER ---")
    print("1. Register Complaint")
    print("2. View Complaints")
    print("3. Update Complaint Status")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        area = input("Enter area name: ").title()
        issue = input("Describe the problem: ")

        complaints.append({
            "area": area,
            "issue": issue,
            "status": "Pending"
        })

        print("Complaint registered successfully!")

    elif choice == "2":
        for i, complaint in enumerate(complaints, 1):
            print("\nComplaint ID:", i)
            print("Area:", complaint["area"])
            print("Issue:", complaint["issue"])
            print("Status:", complaint["status"])

    elif choice == "3":
        cid = int(input("Enter complaint ID: "))

        if 1 <= cid <= len(complaints):
            complaints[cid - 1]["status"] = "Resolved"
            print("Status updated successfully!")
        else:
            print("Invalid complaint ID!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")