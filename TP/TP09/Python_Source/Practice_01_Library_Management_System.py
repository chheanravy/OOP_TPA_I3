# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 1 — Library Management System

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        if book not in self.books:
            self.books.append(book)

    def add_member(self, member):
        if member not in self.members:
            self.members.append(member)

    def borrow_book(self, member, book):
        if member not in self.members or book not in self.books or not book.available:
            return False
        book.available = False
        member.borrowed_books.append(book)
        return True

    def return_book(self, member, book):
        if member not in self.members or book not in self.books or book not in member.borrowed_books:
            return False
        member.borrowed_books.remove(book)
        book.available = True
        return True

    def show_available_books(self):
        print("Available books:")
        for book in self.books:
            if book.available:
                print(f"{book.title} | {book.author} | {book.isbn}")

library = Library()
b1 = Book("Python OOP", "Author A", "ISBN001")
b2 = Book("Data Science", "Author B", "ISBN002")
m1, m2 = Member("Dara", "M001"), Member("Sokha", "M002")
for book in [b1,b2]:
    library.add_book(book)
for member in [m1,m2]:
    library.add_member(member)
library.show_available_books()
borrowed = library.borrow_book(m1,b1)
print("\nBorrow successful:", borrowed)
assert borrowed and not b1.available and b1 in m1.borrowed_books
assert not library.borrow_book(m2,b1)
library.show_available_books()
returned = library.return_book(m1,b1)
print("\nReturn successful:", returned)
assert returned and b1.available and not m1.borrowed_books
assert not library.return_book(m1,b1)
library.show_available_books()
