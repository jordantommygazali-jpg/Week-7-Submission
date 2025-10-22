class membership_system:
    membership_system_name = "library membership system"

    def __init__(self, name, member_id, borrowed_books):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books

    def borrow_book(self, book_name):
        self.borrowed_books = book_name
        print(f"{self.name} with {self.member_id} id borrow {book_name} books, books borrowed are {self.borrowed_books}")

    def return_book(self, book_name):
        self.borrowed_books -= book_name
        print(f"{self.name} with {self.member_id} id returned {book_name} books, books borrowed are {self.borrowed_books}")
    
    def show_info(self):
        print(f"{self.name} borrowed {self.borrowed_books}")

    def get_books(self):
        return self.borrowed_books
    
    def set_books(self):
        return self.borrowed_books
    
    def protect_borrowed_books(self):


account_1 = member("Richard", 1000, 5)


account_1.show_info()
account_1.borrow_book(5)
account_1.return_book(2)

print(account_1.get_books())
print(account_1.borrowed_books)