from book import Book
from member import Member


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    # Add a new book
    def add_book(self, book_id, title, author):
        book = Book(book_id, title, author)
        self.books.append(book)
        print("Book added successfully!")

    # Register a new member
    def add_member(self, member_id, name):
        member = Member(member_id, name)
        self.members.append(member)
        print("Member registered successfully!")

    # Display all books
    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                book.display_book()
                print("-------------------")

    # Search book
    def search_book(self, title):
        for book in self.books:
            if title.lower() in book.title.lower():
                book.display_book()
                return

        print("Book not found!")

    # Issue a book
    def issue_book(self, book_id, member_id):

        for book in self.books:
            if book.book_id == book_id:

                for member in self.members:
                    if member.member_id == member_id:

                        if book.is_available:
                            book.is_available = False
                            member.issued_books.append(book_id)
                            print("Book issued successfully!")
                        else:
                            print("Book is already issued!")
                        return

                print("Member not found!")
                return

        print("Book not found!")

    # Return a book
    def return_book(self, book_id, member_id):

        for book in self.books:
            if book.book_id == book_id:

                for member in self.members:
                    if member.member_id == member_id:

                        if book_id in member.issued_books:
                            book.is_available = True
                            member.issued_books.remove(book_id)
                            print("Book returned successfully!")
                        else:
                            print("This member has not issued this book!")
                        return

                print("Member not found!")
                return

        print("Book not found!")