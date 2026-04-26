from utils import issue_books, books
from fine import fine

def to_days(date_str):
    day, month, year = map(int, date_str.split('-'))
    return day + month * 30 + year * 365


def return_book():
    student = input("Enter student name: ").strip().upper()
    book_name = input("Enter book name: ").strip().upper()
    key = (book_name, student)
    if key in issue_books:
        record = issue_books[key]
        allowed_days = record["days"]
        return_date = input("Enter return date (DD-MM-YYYY): ").strip()
        issue_total = to_days(record["issue_date"])
        return_total = to_days(return_date)
        extra_days = return_total - issue_total - allowed_days
        if extra_days > 0:
            print("Late return!")
            print(f"Extra days: {extra_days}")
            print(f"Fine: {fine(extra_days)}")
        else:
            print("Book returned successfully! - NO FINE)")
        books[book_name] += 1
        del issue_books[key]
    else:
        print("No record found for this student or book.")

