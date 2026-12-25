print("Library management system:")
MENU = """ Options:
1. Add a book
2. Display all books
3. Dispaly available books
4. Display borrowed books
5. Display single book
6. Borrow a book
7. Return a book
8. Exit"""
books = []
ids = []
availability = []
next_id = 1
while True:
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            print("Adding a book: ")
            book_name = input("Book name:")
            ids.append(next_id)
            next_id += 1
            books.append(book_name)
            availability.append(True)
            print(f"Book with id: {ids[-1]} is added")
        case 2:
            print("Displaying all books: ")
            for book_id,book_name,avail in zip(ids,books,availability):
                print(f"ID: {book_id}")
                print(f"Book name: {book_name}")
                print(f"Availability: {avail}")
                print("-"*30)

        case 3:
            print("Displaying available books: ")

        case 4:
            print("Displaying borrowed books: ")
        case 5:
            print("Displaying a single book: ")
            book_id = int(input("Enter the book id:"))
            if book_id in ids:
                index = ids.index(book_id)
                print("-"*30)
                print(f"ID: {book_id}")
                print(f"Book name: {books[index]}")
                print(f"Availability: {availability[index]}")
        case 6:
            print("Borrowing a book: ")
        case 7:
            print("Returning a book: ")
        case 8:
            print("Exiting")
            break
        case _:
            print("Invalid choice")
    print("=" * 30)