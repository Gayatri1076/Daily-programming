print("===== Smart Crop Price Calculator =====")

crops = []
total_income = 0

count = int(input("Enter number of crops: "))

for i in range(count):
    print("\nCrop", i + 1)

    name = input("Enter crop name: ")
    weight = float(input("Enter weight in kg: "))
    price = float(input("Enter price per kg: "))

    if weight < 0 or price < 0:
        print("Invalid details!")
        continue

    income = weight * price
    total_income += income

    crops.append((name, weight, price, income))

print("\n===== Crop Sales Report =====")

for name, weight, price, income in crops:
    print("\nCrop:", name)
    print("Weight:", weight, "kg")
    print("Rate: Rs.", price)
    print("Income: Rs.", income)

print("\nTotal Crop Income: Rs.", total_income)