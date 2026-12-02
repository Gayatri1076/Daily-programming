students = ["Amit", "Rahul", "Priya", "Sneha",
            "Gayatri", "Rutuja", "Kiran", "Neha"]

rooms = 2
seats_per_room = 4

student_index = 0

for room in range(1, rooms + 1):
    print("\nRoom", room)
    print("----------------")

    for seat in range(1, seats_per_room + 1):
        if student_index < len(students):
            print("Seat", seat, ":", students[student_index])
            student_index += 1

print("\nSeating arrangement completed!")s