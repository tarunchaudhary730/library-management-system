from library import Library
from storage import save_data, load_data
from utils import get_integer_input, get_text_input


def main():

    library = Library()

    # Load previously saved data
    load_data(library)

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Display All Books")
        print("4. Search Book")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Display Members")
        print("8. Save Data")
        print("9. Exit")

        choice = get_integer_input("Enter your choice: ")

        if choice == 1:

            book_id = get_integer_input("Enter Book ID: ")
            title = get_text_input("Enter Book Title: ")
            author = get_text_input("Enter Author Name: ")

            library.add_book(book_id, title, author)
            save_data(library)

        elif choice == 2:

            member_id = get_integer_input("Enter Member ID: ")
            name = get_text_input("Enter Member Name: ")

            library.add_member(member_id, name)
            save_data(library)

        elif choice == 3:

            library.display_books()

        elif choice == 4:

            title = get_text_input("Enter Book Title to Search: ")
            library.search_book(title)

        elif choice == 5:

            book_id = get_integer_input("Enter Book ID: ")
            member_id = get_integer_input("Enter Member ID: ")

            library.issue_book(book_id, member_id)
            save_data(library)

        elif choice == 6:

            book_id = get_integer_input("Enter Book ID: ")
            member_id = get_integer_input("Enter Member ID: ")

            library.return_book(book_id, member_id)
            save_data(library)

        elif choice == 7:

            if not library.members:
                print("No members registered.")
            else:
                for member in library.members:
                    member.display_member()
                    print("-------------------")

        elif choice == 8:

            save_data(library)

        elif choice == 9:

            save_data(library)
            print("Thank you for using Library Management System!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()