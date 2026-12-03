import os
os.system("cls")

class Order:
    def __init__ (self, id: int, customer_name: str) -> None:
        self.id = id
        self.customer_name = customer_name
        self.items = []
        self.total_price = 0.0
        print("Yangi buyurtma yaratildi.")

    def add_item(self, product: str, price: float, quantity: int) -> None:
        self.items.append((product, price, quantity))
        print("Mahsulotlar qo'shildi.")

    def remove_item(self, product: str) -> None:
        for item in self.items:
            if item[0] == product:
                self.items.remove(item)
                print(f"{product} o'chirildi.")
                return
        print("Mahsulot topilmadi.")

    def calculate_total(self) -> float:
        total = 0
        for item in self.items:
            total += item[1] * item[2]
        self.total_price = total
        print(f"Umumiy summa: {total} so'm")
        return total


    def __str__(self) -> str:
        self.calculate_total()
        return f"Buyurtma #{self.id} | Xaridor: {self.customer_name} | Jami: {self.total_price} so'm"

buyurtma = Order(id=1, customer_name="Javohir Karimov")

buyurtma.add_item("Olma", 5000, 3)
buyurtma.add_item("Banan", 7000, 2)

buyurtma.calculate_total()

buyurtma.remove_item("Banan")

print(buyurtma)
