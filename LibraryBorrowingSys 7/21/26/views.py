# views.py

from models import books


def show_books():
    print("\n===== ALL BOOKS =====")
    for i, book in enumerate(books, start=1):
        status = "Borrowed" if book["borrowed"] else "Available"
        borrower = book["borrowed_by"] if book["borrowed"] else "-"
        print(f"{i}. {book['title']}")
        print(f"   Author: {book['author']}")
        print(f"   Status: {status}")
        print(f"   Borrowed By: {borrower}")
        print()


def borrow_book():
    show_available_books()

    try:
        choice = int(input("Enter book number to borrow: "))

        if choice < 1 or choice > len(books):
            print("Invalid book number.")
            return

        book = books[choice - 1]

        if book["borrowed"]:
            print("Book is already borrowed.")
        else:
            student = input("Enter student name: ")
            book["borrowed"] = True
            book["borrowed_by"] = student
            print("Book borrowed successfully!")

    except ValueError:
        print("Invalid input.")


def return_book():
    show_borrowed_books()

    try:
        choice = int(input("Enter book number to return: "))

        if choice < 1 or choice > len(books):
            print("Invalid book number.")
            return

        book = books[choice - 1]

        if not book["borrowed"]:
            print("Book is already available.")
        else:
            book["borrowed"] = False
            book["borrowed_by"] = ""
            print("Book returned successfully!")

    except ValueError:
        print("Invalid input.")


def show_available_books():
    print("\n===== AVAILABLE BOOKS =====")
    found = False

    for i, book in enumerate(books, start=1):
        if not book["borrowed"]:
            found = True
            print(f"{i}. {book['title']} - {book['author']}")

    if not found:
        print("No available books.")


def show_borrowed_books():
    print("\n===== BORROWED BOOKS =====")
    found = False

    for i, book in enumerate(books, start=1):
        if book["borrowed"]:
            found = True
            print(f"{i}. {book['title']} - Borrowed by {book['borrowed_by']}")

    if not found:
        print("No borrowed books.")