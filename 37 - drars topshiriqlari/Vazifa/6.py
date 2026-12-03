import os
os.system("cls")

class Flight:
    def __init__(self, flight_number: str, destination: str, capacity: int) -> None:
        self.flight_number = flight_number
        self.destination = destination
        self.capacity = capacity
        self.passengers = []
        print("Yangi reys yaratildi.")

    def add_passenger(self, name: str, seat: str) -> None:
        if len(self.passengers) < self.capacity:
            self.passengers.append((name, seat))
            print("Yo'lovchi qo'shildi.")
        else:
            print("Reysda joy qolmadi.")

    def remove_passenger(self, name: str) -> None:
        for p in self.passengers:
            if p[0] == name:
                self.passengers. remove(p)
                print("Yo'lovchi o'chirildi.")
                return
        print("Yo'lovchi topilmadi.")

    def get_passenger_count(self) -> int:
        return len(self.passengers)

    def __str__ (self) -> str:
        return f"Reys: {self.flight_number} | Manzil: {self.destination} | Yo'lovchilar: {len(self.passengers)} / {(self.capacity)}"
    
reys = Flight(flight_number="HY123", destination="London", capacity=150)

reys.add_passenger("Ali Karimov", "12A")
reys.add_passenger("Vali Usmonov", "12B")

print("Jami yo'lovchilar:", reys.get_passenger_count())

reys. remove_passenger ("Vali Usmonov")

print(reys)