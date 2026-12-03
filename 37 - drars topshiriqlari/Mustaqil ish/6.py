import os
os.system("cls")


class Car:
    def __init__(self, id, brand, model, price, mileage, fuel):
        self.id = id
        self.brand = brand
        self.model = model
        self.price = price
        self.mileage = mileage
        self.fuel = fuel

    def getBrand(self):
        return self.brand

    def getModel(self):
        return self.model

    def getPrice(self):
        return self.price

    def drive(self, distance):
        self.mileage += distance
        self.fuel -= distance * 0.1

    def refuel(self, amount):
        self.fuel += amount

    def toString(self):
        return f"Car[id={self.id}, brand={self.brand}, model={self.model}, price={self.price}, mileage={self.mileage}, fuel={self.fuel}]"


mashina = Car(1, "Freightliner", "Taxi", 43500.0, 0.0, 74.0)
mashina.drive(100)
print(mashina.toString())

mashina.refuel(10)
print(mashina.toString())
