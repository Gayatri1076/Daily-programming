exhibits = {
    "1": {
        "name": "Ancient Coins",
        "year": "500 BC",
        "description": "These coins represent ancient trading systems."
    },
    "2": {
        "name": "Historical Paintings",
        "year": "1800 AD",
        "description": "These paintings show historical events."
    },
    "3": {
        "name": "Ancient Sculptures",
        "year": "300 BC",
        "description": "These sculptures represent ancient art."
    },
    "4": {
        "name": "Old Manuscripts",
        "year": "1200 AD",
        "description": "These manuscripts contain historical writings."
    }
}

while True:
    print("\n--- MUSEUM AUDIO GUIDE ---")

    for key, item in exhibits.items():
        print(key + ".", item["name"])

    print("5. Exit")

    choice = input("\nSelect an exhibit: ")

    if choice in exhibits:
        item = exhibits[choice]

        print("\nExhibit:", item["name"])
        print("Year:", item["year"])
        print("Information:", item["description"])

    elif choice == "5":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice!")