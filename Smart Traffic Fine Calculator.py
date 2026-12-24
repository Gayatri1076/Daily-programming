print("===== Traffic Fine Calculator =====")

vehicle = input("Enter vehicle type (Bike/Car/Truck): ").lower()
speed = int(input("Enter vehicle speed: "))
limit = int(input("Enter speed limit: "))

if speed <= limit:
    print("\nNo Fine! You followed the speed limit.")

else:
    extra_speed = speed - limit

    if vehicle == "bike":
        fine = extra_speed * 10
    elif vehicle == "car":
        fine = extra_speed * 20
    elif vehicle == "truck":
        fine = extra_speed * 30
    else:
        fine = 0

    if fine > 0:
        print("\nVehicle:", vehicle.title())
        print("Extra Speed:", extra_speed)
        print("Traffic Fine: ₹", fine)
    else:
        print("Invalid vehicle type!")