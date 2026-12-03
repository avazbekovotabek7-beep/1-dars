import os
os.system("cls")

class Student:
    def __init__(self, id, first_name, last_name):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.grades = []
        print(f"Yangi talaba yaratildi: {first_name} {last_name} (ID: {id})")
      
    def get_full_name(self) -> str:
        return F"{self.first_name} {self.last_name}"
    
    def add_grades(self, grades: int) -> None:
        self.grades.append(grades)
        print("Baholar qo'shildi: ", self.grades)
        
    def get_average(self) -> float:
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)
    
    def __str__(self) -> str:
        return f"Talaba: {self.get_full_name()} | ID: {self.id} | O'rtacha baho: {self.get_average()}"
    

talaba = Student(id=1, first_name="Ali", last_name="Karimov")

talaba.add_grades(90)
talaba.add_grades(80)
print("O'rtacha bahosi: ", talaba.get_average())

print(talaba)
