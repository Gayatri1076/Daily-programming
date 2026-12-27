print("===== Power Usage Analyzer =====")

appliances = int(input("How many appliances? "))

total_units = 0

for i in range(appliances):
    print("\nAppliance", i + 1)

    name = input("Enter appliance name: ")
    watts = float(input("Enter power in watts: "))
    hours = float(input("Daily usage hours: "))

    units = (watts * hours) / 1000
    total_units += units

    print(name, "Daily Usage:", round(units, 2), "kWh")

print("\n===== Daily Power Report =====")
print("Total Daily Consumption:", round(total_units, 2), "kWh")
print("Monthly Estimated Usage:", round(total_units * 30, 2), "kWh")

if total_units > 10:
    print("Status: High Power Consumption")
elif total_units > 5:
    print("Status: Moderate Power Consumption")
else:
    print("Status: Low Power Consumption")