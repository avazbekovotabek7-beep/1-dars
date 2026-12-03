import os
os.system("cls")

class TaskManager:
    def __init__(self) -> None:
        self.tasks = []
        print("Yangi vazifa menejeri yaratildi.")
        
    def add_task(self, title: str) -> None:
        task_id = len(self.tasks) + 1
        self.tasks.append((task_id, title, False))
        print(" Vazifalar qo'shildi.")
        
    def complete_task(self, task_id: int) -> None:
        for i in range(len(self.tasks)):
            if self.tasks[i][0] == task_id:
                self.tasks[i] = (task_id, self.tasks[i][1], True)
                print(f"{task_id}-vazifa bajarildi.")
                return
        print("Vazifa topilmadi")
    
    def delete_task(self, task_id: int) -> None:
        for task in self.tasks:
                if task[0] == task_id:
                    self.tasks.remove(task)
                    print(f"{task_id}-vazifa o'chirildi.")
                    return
        print("Vazifa topilmadi")
        
    def list_tasks(self) -> None:
        print("Barcha vazifalar ro'yhati chiqarilfi")
        for task in self.tasks:
            if task[2] == True:
                holat = "Bajarildi"
            else:
                holat = "Bajarilmagan"
            print(f"{task[0]}. {task[1]} - {holat}")
                
    
manager = TaskManager()
manager.add_task("Python loyihasini tugatish")
manager.add_task("MySQL bilan ishlashni o'rganish")

manager.complete_task(1)
manager.delete_task(2)

manager.list_tasks()