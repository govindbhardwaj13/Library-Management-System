from utils import books, issue_books

def issue():
    book_name = input("Enter book name: ").strip().upper()
    if book_name in books and books[book_name] > 0 :
        student = input("Enter student name: ").strip().upper()
        days = int(input("Enter duration (No of days to return): "))
        issue_date = input("Enter issue date (DD-MM-YYYY): ").strip()
        key =  (book_name, student)
        issue_books[key] = {"days": days, "issue_date": issue_date}
        books[book_name] -= 1
        print(f"Book {book_name} issued to {student} for {days} days successfully!")

    else:
        print("Book not available")