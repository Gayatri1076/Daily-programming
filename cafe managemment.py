def run_cafe():
    # Menu dictionary with items and prices in INR
    menu = {
        "Espresso": 120,
        "Cappuccino": 160,
        "Cold Coffee": 180,
        "Masala Chai": 60,
        "Veg Sandwich": 140,
        "Pasta": 250,
        "Brownie": 130,
    }

    order = {}
    gst_rate = 0.05  # 5% GST

    print("=" * 38)
    print("       WELCOME TO PYTHON CAFE       ")
    print("=" * 38)
    print("\n--- MENU ---")
    for item, price in menu.items():
        print(f"{item:<18} : ₹{price}")
    print("-" * 38)

    # Order taking loop
    while True:
        choice = input(
            "\nEnter item name (or type 'done' to finish): "
        ).strip().title()

        if choice == "Done":
            break

        if choice in menu:
            try:
                qty = int(input(f"Enter quantity for {choice}: "))
                if qty <= 0:
                    print("Please enter a quantity greater than 0.")
                    continue
                order[choice] = order.get(choice, 0) + qty
                print(f"Added {qty} x {choice} to your order.")
            except ValueError:
                print("Invalid input. Please enter a valid number for quantity.")
        else:
            print("Sorry, that item is not on the menu. Please check the spelling.")

    # Receipt generation
    if not order:
        print("\nNo items ordered. Thank you for visiting!")
        return

    print("\n" + "=" * 38)
    print("             FINAL RECEIPT            ")
    print("=" * 38)

    subtotal = 0
    for item, qty in order.items():
        item_total = menu[item] * qty
        subtotal += item_total
        print(f"{item:<15} x{qty:<3} = ₹{item_total:>6.2f}")

    gst_amount = subtotal * gst_rate
    grand_total = subtotal + gst_amount

    print("-" * 38)
    print(f"{'Subtotal':<20} : ₹{subtotal:>6.2f}")
    print(f"{'GST (5%)':<20} : ₹{gst_amount:>6.2f}")
    print(f"{'Grand Total':<20} : ₹{grand_total:>6.2f}")
    print("=" * 38)
    print("      Thank you! Visit again!         ")


if __name__ == "__main__":
    run_cafe()