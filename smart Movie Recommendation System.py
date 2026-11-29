movies = {
    "action": ["Avengers", "Batman", "Iron Man"],
    "comedy": ["3 Idiots", "Hera Pheri", "Chup Chup Ke"],
    "horror": ["The Conjuring", "Annabelle", "Insidious"],
    "romance": ["Titanic", "Jab We Met", "Sita Ramam"],
    "sci-fi": ["Interstellar", "Inception", "The Matrix"]
}

print("Available Genres:")
for genre in movies:
    print("-", genre.title())

choice = input("\nChoose your favourite genre: ").lower()

if choice in movies:
    print("\nRecommended Movies:")
    for movie in movies[choice]:
        print("🎥", movie)
else:
    print("Genre not available!")