import os
os.system("cls")

class Market:
    def __init__(self, name: str, address: str) -> None:
        self.products = {}
        self.balance = 0
        self.name = name
        self.address = address

    def get_products_info(self) -> str:
        text = "Bozorda mavjud mahsulotlar:\n"
        for nomi in self.products:
            narx = self.products[nomi]["price"]
            soni = self.products[nomi]["quantity"]
            text += f"{nomi} - {narx} so'm, {soni} dona\n"
        return text

    def add_product(self, product: str, price: float, quantity: int) -> None:
        self.products[product] = {"price": price, "quantity": quantity}
        print(f"{quantity} dona {product} mahsuloti qo'shildi.")
        print("Mahsulotlar:", self.products)

    def add_money(self, amount: float):
        self.balance += amount
        print(f"Hisobga {amount} so'm qo'shildi. Joriy balans: {self.balance} so'm")

    def remove_product(self, product: str) -> None:
        if product in self.products:
            self.products.pop(product)
            print(f"{product} mahsuloti o'chirildi.")
            print("Mahsulotlar:", self.products)

    def sell(self, product: str, quantity: int) -> None:
        if product in self.products and self.products[product]["quantity"] >= quantity:
            jami = self.products[product]["price"] * quantity
            self.products[product]["quantity"] -= quantity
            print(f"{quantity} dona {product} mahsuloti sotildi. Jami: {jami} so'm")
            self.add_money(jami)
            print("Mahsulotlar:", self.products)
        else:
            print("Mahsulot yetarli emas yoki topilmadi.")


bozor = Market("Supermarket", "Toshkent, O'zbekiston")
bozor.add_product("Olma", 5000, 10)
bozor.add_product("Banan", 7000, 5)
print(bozor.get_products_info())

bozor.sell("Olma", 3)
print(bozor.get_products_info())

bozor.remove_product("Banan")
print(bozor.get_products_info())