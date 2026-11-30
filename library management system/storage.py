import json
import os

from book import Book
from member import Member


FILE_NAME = "library_data.json"


# Save library data
def save_data(library):

    data = {
        "books": [],
        "members": []
    }

    for book in library.books:
        data["books"].append({
            "book_id": book.book_id,
            "title": book.title,
            "author": book.author,
            "is_available": book.is_available
        })

    for member in library.members:
        data["members"].append({
            "member_id": member.member_id,
            "name": member.name,
            "issued_books": member.issued_books
        })

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


# Load library data
def load_data(library):

    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    library.books.clear()
    library.members.clear()

    for item in data["books"]:
        book = Book(
            item["book_id"],
            item["title"],
            item["author"]
        )

        book.is_available = item["is_available"]
        library.books.append(book)

    for item in data["members"]:
        member = Member(
            item["member_id"],
            item["name"]
        )

        member.issued_books = item["issued_books"]
        library.members.append(member)

    print("Data loaded successfully!")