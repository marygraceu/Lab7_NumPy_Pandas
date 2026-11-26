books = []

print("========================================")
print("     LIBRARY BOOK MANAGEMENT SYSTEM")
print("========================================")

# Add Books
while True:
    try:
        number_of_books = int(input("Enter the number of books to add: "))

        if number_of_books > 0:
            break
        print("Please enter at least one book.")

    except ValueError:
        print("Invalid input! Enter a number.")

for i in range(number_of_books):
    print(f"\nEnter details for Book {i + 1}")

    title = input("Book Title: ").strip()
    author = input("Author: ").strip()

    while not title:
        print("Book title cannot be empty.")
        title = input("Book Title: ").strip()

    while not author:
        print("Author cannot be empty.")
        author = input("Author: ").strip()

    books.append({
        "title": title,
        "author": author,
        "status": "Available"
    })

print("\nBooks successfully added!")

# Display Books
def display_books():
    print("\n========== BOOK LIST ==========")

    for i, book in enumerate(books, start=1):
        print(f"\nBook {i}")
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", book["status"])

# Borrow Book
def borrow_book():
    title = input("Enter book title to borrow: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "Available":
                book["status"] = "Borrowed"
                print("Book successfully borrowed!")
            else:
                print("Book is already borrowed.")
            return

    print("Book does not exist.")

# Return Book
def return_book():
    title = input("Enter book title to return: ").strip()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "Borrowed":
                book["status"] = "Available"
                print("Book successfully returned!")
            else:
                print("Book is not currently borrowed.")
            return

    print("Book does not exist.")

# Main Menu
while True:
    print("\n========== LIBRARY MENU ==========")
    print("1. Display Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        display_books()
    elif choice == "2":
        borrow_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice! Select 1-4.")