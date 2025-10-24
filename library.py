class Book:
    def __init__(self, id, title, author, quantity):
        self.id = id
        self.title = title
        self.author = author
        self.quantity = quantity

    def display_book_info(self):
        print(f"{self.id}, {self.title} by {self.author}, {self.quantity} copies")

    def availability(self):
        return self.quantity > 0
    
    def update_quantity(self, quantity):
        self.quantity += quantity

class Library:
    def __init__(self):
        self.books = []

    def add_books(self, book):
        self.books.append(book)

    def list_books(self):
        if not self.books:
            print("No available books")
        else:
            print("Available Books:")
            for book in self.books:
                book.display_book_info()
    def add_new_book(self):
        book_id = int(input("Enter BookId: "))
        if any(id for book in self.books if book.id == book_id):
            return "The ID already exist"
        
        title = input("Enter Book Title: ")
        author = input("Enter Author: ")
        quantity = int(input("Copies: "))

        new_book = Book(book_id, title, author, quantity)
        self.add_books(new_book)
        print(f"{title} added successfully")

    def remove_books(self):
        book_id = int(input("Enter BookID: "))
        for book in self.books:
            if book_id == book.id:
                self.books.remove(book)
                break
        print("Book Successfully removed")

class Member():
    def __init__(self, id, name):
        self.name = name
        self.id = id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.availability():
            self.borrowed_books.append(book.title)
            book.update_quantity(-1)
            print(f"{self.name} borrowed {book.title}")
        else:
            print(f"sorry {book.title} not available")

    def return_book(self, book):
        if not self.borrowed_books:
            print("No book to return")
        else:
            if book.title in self.borrowed_books:
                self.borrowed_books.remove(book.title)
                book.update_quantity(1)
                print(f"You have returned {book.title} to the library")
            else:
                print("No such book in your borrowed books")

    def view_borrowed_books(self):
        if not self.borrowed_books:
            print("No available books")
        else:
            for book in self.borrowed_books:
                print(book)



book = Book(1, "NakedStats", "John Doe", 4)
book1 = Book(2, "Python for data analysis", "Wes Mckinney", 3)
book2 = Book(3, "Fluent Python", "Luciano", 3)
book3 = Book(4, "Algebra and Trigonometry", "OpenStax", 2)
book4 = Book(5, "Linear Algebra", "Gilbert strang", 6)
library = Library()

library.add_books(book)
library.add_books(book1)
library.add_books(book2)
library.add_books(book3)
library.add_books(book4)

library.list_books()

"""member = Member(1, "Mohammed")
member.borrow_book(book)
member.view_borrowed_books()

library.list_books()
member.return_book(book)"""
library.add_new_book()
library.list_books()
library.remove_books()
library.list_books()
