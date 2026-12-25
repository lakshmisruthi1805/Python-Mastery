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
while True:
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            print("Adding a book: ")
        case 2:
            print("Displaying all books: ")
        case 3:
            print("Displaying available books: ")
        case 4:
            print("Displaying borrowed books: ")
        case 5:
            print("Displaying a single book: ")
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