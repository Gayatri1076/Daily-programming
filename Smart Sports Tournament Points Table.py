teams = {
    "India": 0,
    "Australia": 0,
    "England": 0,
    "South Africa": 0
}

print("----- TOURNAMENT POINTS TABLE -----")

for i in range(3):
    print("\nMatch", i + 1)

    team1 = input("Enter first team: ").title()
    team2 = input("Enter second team: ").title()

    if team1 not in teams or team2 not in teams or team1 == team2:
        print("Invalid teams!")
        continue

    winner = input("Enter winner name (or Draw): ").title()

    if winner == "Draw":
        teams[team1] += 1
        teams[team2] += 1

    elif winner == team1:
        teams[team1] += 2

    elif winner == team2:
        teams[team2] += 2

    else:
        print("Invalid winner!")

print("\n----- FINAL POINTS TABLE -----")

ranking = sorted(teams.items(),
                 key=lambda x: x[1],
                 reverse=True)

for position, (team, points) in enumerate(ranking, 1):
    print(position, team, "-", points, "points")