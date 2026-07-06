class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False


class Library:
    def __init__(self):
        self.books = []

    # Add Book
    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        self.books.append(book)

        print("Book added successfully!\n")

    # Display Books
    def display_books(self):
        if len(self.books) == 0:
            print("No books available.\n")
            return

        print("\nLibrary Books")
        print("-" * 60)
        print("{:<10} {:<20} {:<20} {:<10}".format(
            "ID", "Title", "Author", "Status"))
        print("-" * 60)

        for book in self.books:
            status = "Issued" if book.issued else "Available"
            print("{:<10} {:<20} {:<20} {:<10}".format(
                book.book_id, book.title, book.author, status))
        print()

    # Issue Book
    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")

        for book in self.books:
            if book.book_id == book_id:
                if not book.issued:
                    book.issued = True
                    print("Book issued successfully!\n")
                else:
                    print("Book is already issued.\n")
                return

        print("Book not found.\n")

    # Return Book
    def return_book(self):
        book_id = input("Enter Book ID to return: ")

        for book in self.books:
            if book.book_id == book_id:
                if book.issued:
                    book.issued = False
                    print("Book returned successfully!\n")
                else:
                    print("Book was not issued.\n")
                return

        print("Book not found.\n")

    # Search Book
    def search_book(self):
        title = input("Enter Book Title to search: ")

        found = False
        for book in self.books:
            if book.title.lower() == title.lower():
                status = "Issued" if book.issued else "Available"
                print("\nBook Found")
                print("Book ID :", book.book_id)
                print("Title   :", book.title)
                print("Author  :", book.author)
                print("Status  :", status)
                print()
                found = True

        if not found:
            print("Book not found.\n")


# Main Program
library = Library()

while True:
    print("===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        library.issue_book()

    elif choice == "4":
        library.return_book()

    elif choice == "5":
        library.search_book()

    elif choice == "6":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.\n")
