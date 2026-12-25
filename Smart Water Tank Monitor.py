print("===== Smart Water Tank Monitor =====")

capacity = float(input("Enter tank capacity (litres): "))
water = float(input("Enter current water (litres): "))

if capacity <= 0 or water < 0 or water > capacity:
    print("Invalid tank details!")

else:
    percentage = (water / capacity) * 100
    empty = capacity - water

    print("\n===== Tank Report =====")
    print("Tank Capacity:", capacity, "Litres")
    print("Available Water:", water, "Litres")
    print("Empty Space:", empty, "Litres")
    print("Water Level:", round(percentage, 2), "%")

    if percentage >= 80:
        print("Status: Tank Almost Full")
    elif percentage >= 40:
        print("Status: Water Level Normal")
    elif percentage > 0:
        print("Status: Low Water")
    else:
        print("Status: Tank Empty")