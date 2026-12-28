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
books = ["Harry Potter and the philosopher's stone","Harry Potter and The Chamber of Secrets",]
ids = [1,2]
availability = [True,False]
next_id = 3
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
            for book_id,book_name,avail in zip(ids,books,availability):
                if avail == True:
                    print(f"ID: {book_id}")
                    print(f"Book name: {book_name}")

        case 4:
            print("Displaying borrowed books: ")
            for book_id,book_name,avail in zip(ids,books,availability):
                if avail == False:
                    print(f"ID: {book_id}")
                    print(f"Book name: {book_name}")
        case 5:
            print("Displaying a single book: ")
            book_id = int(input("Enter the book id:"))
            if book_id in ids:
                index = ids.index(book_id)
                print("-"*30)
                print(f"ID: {book_id}")
                print(f"Book name: {books[index]}")
                print(f"Availability: {availability[index]}")
            else:
                print("Book not found...")
        case 6:
            print("Borrowing a book: ")
            book_id = int(input("Enter the book id: "))
            if book_id in ids:
                index = ids.index(book_id)
                if availability[index]:
                    availability[index] = False 
                    print(f"Book with ID:{book_id} is borrowed")
                else:
                    print(f"Book with ID:{book_id} is not available.")
            else:
                print("Book is not found...")
        case 7:
            print("Returning a book: ")
            book_id = int(input("Enter the book id: "))
            if book_id in ids:
                index = ids.index(book_id)
                availability[index] = True
                print(f"Book with ID: {book_id} is returned..")
            else:
                print("Book not found..")
        case 8:
            print("Exiting")
            break
        case _:
            print("Invalid choice")
    feedback = input("Do you want to continue? [y/n]: ")
    print("=" * 30)
    if feedback == "y":
        continue
    else:
        break