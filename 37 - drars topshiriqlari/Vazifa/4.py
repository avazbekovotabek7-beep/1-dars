import os
os.system("cls")

class HotelRoom:
    def __init__(self, room_number: int, room_type: str, price_per_night: float) -> None:
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_available = True
        print("Yangi xona qo'shildi.")

    def book(self) -> None:
        if self.is_available == True:
            self.is_available = False
            print("Xona band qilindi.")
        else:
            print("Xona hozir band.")

    def checkout(self) -> None:
        self.is_available = True
        print("Xona bo'shatildi.")

    def get_info(self) -> str:
        if self.is_available == True:
            holat = "Mavjud"
        else:
            holat = "Band"
        return f"Xona {self.room_number} | Turi: {self.room_type} | Narx: {self.price_per_night} so'm | Holat: {holat}"
    
xona = HotelRoom(room_number=101, room_type="Deluxe", price_per_night=250000)

xona.book()
print(xona.get_info())