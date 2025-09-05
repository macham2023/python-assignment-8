"""
TASK: Create a Library class.

Requirements:
1. The class should track available books (list).
2. Provide a method to add new books to the library.
3. Provide a method for users to borrow books.
   - Remove the borrowed book from available list.
   - Store borrowed books with user info.
4. Provide a method for returning borrowed books.
5. Provide a method to show all available books.

Example Usage:
    lib = Library()
    lib.add_book("Python 101")
    lib.add_book("Data Science Handbook")
    lib.borrow_book("Alice", "Python 101")
    print(lib.show_available_books())  # ["Data Science Handbook"]
    lib.return_book("Alice")
    print(lib.show_available_books())  # ["Data Science Handbook", "Python 101"]
"""
class Library:

    def __init__(self):
        self.library = []
        self.borrowed_book = {}

    def add_book(self,name):
        if name in self.library:
            print(f"{name} alredy exist")
        else:
            self.library.append(name)

    def borrow_book(self,title,user_name):
        
        if title in self.library:
            self.library.remove(title)
            self.borrowed_book[user_name]= title
            print(self.borrowed_book)
        else:
            print(f"{title} not available")
    
    def return_book(self,name):
        if name in self.borrowed_book:
            self.library.append(name)
            self.borrowed_book.pop(name)
            print(self.borrowed_book)
            print(self.library)
        else:
            print(f"{name} is not availabe in the borrowed_book dictonary")

    def show_available_books(self):
        return self.library
        
lib = Library()
lib.add_book("physics")
lib.add_book("geography")
lib.borrow_book("physics","charity")
lib.return_book("charity")
print(lib.show_available_books())