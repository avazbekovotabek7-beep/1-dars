import os
os.system("cls")

class Movie:
    def __init__(self, id: int, title: str, genre: str, duration: int, rating: float) -> None:
        self.id = id
        self.title = title
        self.genre = genre
        self.duration = duration
        self.rating = rating
        print("Film ma'lumotlari yaratildi.")

    def update_rating(self, new_rating: float) -> None:
        self.rating = new_rating
        print(f"Reyting yangilandi. Yangi reyting: {self.rating}")

    def __str__ (self) -> str:
        return f"Film: {self.title} | Janr: {self.genre} | Davomiyligi: {self.duration} daqiqa | Reyting: {self.rating}"

film = Movie(id=1, title="Titanic", genre="Drama", duration=195, rating=9.0)

film.update_rating(9.5)

print(film)