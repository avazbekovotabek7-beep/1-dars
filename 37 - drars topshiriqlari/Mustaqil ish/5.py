import os
os.system("cls")

class Book:
    def __init__(self, id, name, auther, price, new_price, soni):
        self.id = id
        self.name = name
        self.auther = auther
        self.price = price
        self.new_price =new_price 
        self.soni = soni
    def get_id(self):
        return self.id
    
    def set_id(self, new):
        self.id = new
        
    def get_name(self):
        return self.name
    
    def set_name(self, new):
        self.name = new
        
    def get_auther(self):
        return self.auther
    
    def set_auther(self, new):
        self.auther = new
        
    def get_price(self):
        return self.price
    
    def set_price(self, new):
        self.price = new
        
    def get_new_price(self):
        return self.new_price
    
    def set_new_price(self, new):
        self.new_price = new
        
    def get_soni(self):
        return self.soni
    
    def set_soni(self, new):
        self.soni = new
        
    def __str__(self):
        return f"{self.id}. {self.name} - {self.auther}, narxi: {self.price}, yangi narxi: {self.new_price}, soni: {self.soni}"
Kitob = Book(1, "Yashamoq", "Yu Hua", 75000, 80000, 1)
print(Kitob)