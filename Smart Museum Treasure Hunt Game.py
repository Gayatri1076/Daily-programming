import random

treasures = {
    "forest": "Look near the green trees.",
    "river": "Search where water flows.",
    "mountain": "Look at the highest point.",
    "garden": "Find the place full of flowers."
}

location = random.choice(list(treasures.keys()))

print("----- TREASURE HUNT GAME -----")
print("\nYour clue:")
print(treasures[location])

guess = input("\nWhere is the treasure hidden? ").lower()

if guess == location:
    print("Congratulations! Treasure Found! 🎉")
else:
    print("Wrong location!")
    print("Correct location was:", location)

print("\nGame Over!")