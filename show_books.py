from utils import books
def show():
    if books:
        print("\nAvailable Books:")
        for book, quantity in books.items():
            if quantity > 0:
                print(f"{book} - Quantity: {quantity}")
    else:
        print("No books available")