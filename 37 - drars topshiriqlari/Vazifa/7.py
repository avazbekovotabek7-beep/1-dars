import os
os.system("cls")

class ShoppingCart:
    def __init__(self) -> None:
        self.items = []
        print("Savatcha yaratildi.")

    def add_item(self, product: str, quantity: int) -> None:
        self.items.append((product, quantity))
        print("Mahsulot qo'shildi.")

    def remove_item(self, product: str) -> None:
        for item in self.items:
            if item[0] == product:
                self.items.remove(item)
                print("Mahsulot o'chirildi.")
                return
        print("Mahsulot topilmadi.")

    def view_cart(self) -> None:
        print("Savatchadagi mahsulotlar:", self.items)

    def checkout(self, prices: dict) -> float:
        total = 0
        for item in self.items:
            total += prices[item[0]] * item[1]
        print(f"Umumiy summa: {total} so'm")
        return total

savatcha = ShoppingCart()
savatcha.add_item("Olma", 3)
savatcha.add_item("Banan", 2)

savatcha.view_cart()

narxlar = {"Olma": 5000, "Banan": 7000}
savatcha. checkout (narxlar)