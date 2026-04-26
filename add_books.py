from utils import books
def add():
    book_name = input("Enter the Book name to add: ").strip().upper()
    if book_name in books:
        books[book_name] += 1
        print(f"Book already exists. \nQuantity updated to {books[book_name]}")
    else:
        books[book_name] = 1
        print(f"Book {book_name} added successfully!")