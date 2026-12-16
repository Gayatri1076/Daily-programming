visitors = {}

days = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"]

for day in days:
    count = int(input(f"Enter visitors on {day}: "))

    visitors[day] = count

total = sum(visitors.values())
average = total / len(visitors)

busiest_day = max(visitors, key=visitors.get)
quietest_day = min(visitors, key=visitors.get)

print("\n----- VISITOR ANALYTICS -----")

print("Total Visitors:", total)
print("Daily Average:", round(average, 2))
print("Busiest Day:", busiest_day)
print("Quietest Day:", quietest_day)

print("\nWeekly Visitor Report:")

for day, count in visitors.items():
    print(day, ":", count, "visitors")