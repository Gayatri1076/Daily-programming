items = {
    "Laptop": 25000,
    "Mobile": 10000,
    "Camera": 15000
}

bids = {}

print("----- ONLINE AUCTION -----")

for item, price in items.items():
    print("\nItem:", item)
    print("Starting Price: ₹", price)

    name = input("Enter bidder name: ")
    amount = float(input("Enter your bid: ₹"))

    if amount > price:
        bids[item] = (name, amount)
        print("Bid accepted!")
    else:
        print("Bid must be higher than starting price!")

print("\n----- AUCTION RESULTS -----")

for item, bid in bids.items():
    print("Item:", item)
    print("Winner:", bid[0])
    print("Winning Bid: ₹", bid[1])