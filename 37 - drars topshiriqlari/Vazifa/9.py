import os
os.system("cls")

class Course:
    def __init__(self, id: int, name: str, instructor: str) -> None:
        self.id = id
        self.name = name

        self.instructor = instructor
        self.students = []
        print(f"Yangi kurs: {name} | 0'qituvchi: {instructor}")

    def add_student(self, student_id: int, first_name: str, last_name: str) -> None:
        self.students.append((student_id, first_name, last_name))
        print("Talabalar qo'shildi:", self.students)

    def remove_student(self, student_id: int) -> None:
        for s in self.students:
            if s[0] == student_id:
                self.students. remove(s)
                print(f"Talaba ID {student_id} o'chirildi.")
            return
        print("Talaba topilmadi.")

    def get_student_count(self) -> int:
        return len(self.students)

    def __str__(self) -> str:
        return f"Kurs: {self.name} | 0'qituvchi: {self.instructor} | Talabalar soni: {len(self.students)}"
    
kurs = Course(id=101, name= "Python", instructor="Olimov Rustam")

kurs.add_student(1, "Ali", "Karimov")
kurs.add_student(2, "Vali", "Usmonov")

print("Jami talablar: ", kurs.get_student_count())

kurs.remove_student(1)

print(kurs)