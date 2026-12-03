import os
os.system("cls")

class  BankAccount:
    def __init__(self, account_number, owner, balance = 0.0):
        self.account_number= account_number
        self.owner = owner
        self.balance = balance
        print(f"Yangi hisob qo'shildi: {account_number} {owner} {balance}")
      
    def deposit(self, amount: float) -> None:
        self.balance += amount
        print(f"Joriy balans: {self.balance}")
    
    def withdraw(self, amount: float) -> None:
        self.balance -= amount
        print(f"Joriy balans: {self.balance}")
        
    def get_balance(self) -> float:
        return self.balance
    
    def __str__(self) -> str:
        return f"Bank_hisobi: {self.account_number} | Owner: {self.owner} | Mablag': {self.get_balance()}"
    

hisob =  BankAccount(account_number="1324",owner="Ali Karimov")

hisob.deposit(500000)
# Balansga 500000 so'm qo'shildi. Joriy balans: 500000 so'm
hisob.withdraw(200000)
# 200000 so'm yechildi. Joriy balans: 300000 so'm
print("Joriy balans: ", hisob.get_balance())

print(hisob)
