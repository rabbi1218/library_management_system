class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"[ID: {self.book_id}] '{self.title}' by {self.author} - Status: {status}"


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print(f"\nError: Book with ID {book_id} already exists.")
            return
        new_book = Book(book_id, title, author)
        self.books[book_id] = new_book
        print(f"\n Book '{title}' added successfully!")

    def display_books(self):
        if not self.books:
            print("\n The library is currently empty.")
            return
        print("\n--- Library Catalog ---")
        for book in self.books.values():
            print(book)

    def borrow_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("\n Error: Book ID not found.")
        elif book.is_borrowed:
            print(f"\n Error: '{book.title}' is already borrowed.")
        else:
            book.is_borrowed = True
            print(f"\n Success: You have successfully borrowed '{book.title}'.")

    def return_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("\n Error: Book ID not found.")
        elif not book.is_borrowed:
            print(f"\n Error: '{book.title}' was not checked out.")
        else:
            book.is_borrowed = False
            print(f"\nS uccess: '{book.title}' has been returned.")


def main():
    library = Library()
    
    library.add_book("101", "The Great Gatsby", "F. Scott Fitzgerald")
    library.add_book("102", "To Kill a Mockingbird", "Harper Lee")
    library.add_book("103", "1984", "George Orwell")
    library.add_book("105","demon slayer kimestu no yaiba", "gege akkutami")
    

    while True:
        print("\n=============================")
        print("  LIBRARY MANAGEMENT SYSTEM  ")
        print("=============================")
        print("1. View All Books")
        print("2. Add a New Book")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            library.display_books()
        elif choice == '2':
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author Name: ").strip()
            if book_id and title and author:
                library.add_book(book_id, title, author)
            else:
                print("\n Error: All fields are required.")
        elif choice == '3':
            book_id = input("Enter Book ID to borrow: ").strip()
            library.borrow_book(book_id)
        elif choice == '4':
            book_id = input("Enter Book ID to return: ").strip()
            library.return_book(book_id)
        elif choice == '5':
            print("\nGoodbye! Thank you for using the Library Management System.")
            break
        else:
            print("\nInvalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
