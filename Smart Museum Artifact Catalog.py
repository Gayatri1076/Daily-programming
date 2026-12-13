artifacts = {}

while True:
    print("\n--- MUSEUM CATALOG ---")
    print("1. Add Artifact")
    print("2. Search Artifact")
    print("3. View All Artifacts")
    print("4. Delete Artifact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter artifact name: ").title()
        year = input("Enter historical year: ")
        category = input("Enter category: ").title()

        artifacts[name] = {
            "year": year,
            "category": category
        }

        print("Artifact added successfully!")

    elif choice == "2":
        name = input("Enter artifact name: ").title()

        if name in artifacts:
            print("Name:", name)
            print("Year:", artifacts[name]["year"])
            print("Category:", artifacts[name]["category"])
        else:
            print("Artifact not found!")

    elif choice == "3":
        for name, details in artifacts.items():
            print("\nArtifact:", name)
            print("Year:", details["year"])
            print("Category:", details["category"])

    elif choice == "4":
        name = input("Enter artifact name: ").title()

        if name in artifacts:
            del artifacts[name]
            print("Artifact deleted!")
        else:
            print("Artifact not found!")

    elif choice == "5":
        print("Catalog closed!")
        break

    else:
        print("Invalid choice!")