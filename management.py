import json

# File to store library data
LIBRARY_FILE = "library.txt"

def load_library():
    """Load library data from file."""
    try:
        with open(LIBRARY_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_library(library):
    """Save library data to file."""
    with open(LIBRARY_FILE, "w") as file:
        json.dump(library, file, indent=4)

def add_book(library):
    """Add a book to the library."""
    title = input("Enter the book title: ")
    author = input("Enter the author: ")
    publication_year = int(input("Enter the publication year: "))
    genre = input("Enter the genre: ")
    read_status = input("Have you read this book? (yes/no): ").strip().lower() == "yes"
    
    library.append({
        "title": title,
        "author": author,
        "publication_year": publication_year,
        "genre": genre,
        "read_status": read_status
    })
    print("Book added successfully!\n")

def remove_book(library):
    """Remove a book by title."""
    title = input("Enter the title of the book to remove: ")
    for book in library:
        if book["title"].lower() == title.lower():
            library.remove(book)
            print("Book removed successfully!\n")
            return
    print("Book not found.\n")

def search_books(library):
    """Search for books by title or author."""
    print("Search by:\n1. Title\n2. Author")
    choice = input("Enter your choice: ")
    query = input("Enter the search term: ").lower()
    matches = [book for book in library if query in book["title"].lower() or query in book["author"].lower()]
    
    if matches:
        print("Matching Books:")
        for i, book in enumerate(matches, 1):
            print(f"{i}. {book['title']} by {book['author']} ({book['publication_year']}) - {book['genre']} - {'Read' if book['read_status'] else 'Unread'}")
    else:
        print("No matching books found.")
    print()

def display_books(library):
    """Display all books in the library."""
    if not library:
        print("Your library is empty.\n")
        return
    
    print("Your Library:")
    for i, book in enumerate(library, 1):
        print(f"{i}. {book['title']} by {book['author']} ({book['publication_year']}) - {book['genre']} - {'Read' if book['read_status'] else 'Unread'}")
    print()

def display_statistics(library):
    """Display statistics about the library."""
    total_books = len(library)
    read_books = sum(1 for book in library if book["read_status"])
    percentage_read = (read_books / total_books * 100) if total_books else 0
    
    print(f"Total books: {total_books}")
    print(f"Percentage read: {percentage_read:.2f}%\n")

def main():
    """Main function to run the program."""
    library = load_library()
    
    while True:
        print("Menu")
        print("1. Add a book")
        print("2. Remove a book")
        print("3. Search for a book")
        print("4. Display all books")
        print("5. Display statistics")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        print()
        
        if choice == "1":
            add_book(library)
        elif choice == "2":
            remove_book(library)
        elif choice == "3":
            search_books(library)
        elif choice == "4":
            display_books(library)
        elif choice == "5":
            display_statistics(library)
        elif choice == "6":
            save_library(library)
            print("Library saved to file. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
