import os
os.system("cls")

class LibraryBook:
    def __init__(self, book_id: int, title: str, author: str) -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True
        print("Kitob kutubxonaga qo'shildi.")

    def borrow(self) -> None:
        if self.is_available == True:
            self.is_available = False
            print("Kitob band qilindi.")
        else:
            print("Kitob hozir band.")

    def return_book(self) -> None:
        self.is_available = True
        print("Kitob qaytarildi.")

    def get_info(self) -> str:
        if self.is_available == True:
            holat = "Mavjud"
        else:
            holat = "Band"
        return f'Kitob: "{self. title}" | Muallif: {self.author} | Holat: {holat}'
    
kitob = LibraryBook(book_id=101, title="Sariq devni minib", author="Xudoyberdi To'xtaboyev")

kitob.borrow()
kitob.return_book()
print(kitob.get_info())