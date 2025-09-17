#!/usr/bin/env python3
FILENAME = "book_catalog.txt"

book_catalog = {
    "001": {"title": "1984", "author": "George Orwell", "year": 1949, "genre": "Dystopian", "rating": 4.8},
    "002": {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "genre": "Fiction", "rating": 4.9},
    "003": {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "genre": "Fiction", "rating": 4.7},
    "004": {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813, "genre": "Romance", "rating": 4.6},
    "005": {"title": "Moby-Dick", "author": "Herman Melville", "year": 1851, "genre": "Adventure", "rating": 4.3},
}

def save_book(book_catalog):
    with open(FILENAME, "w") as file:
        file.write("ID   | Title                            | Author             | Year | Genre          | Rating\n")
        for book_id, book in book_catalog.items():
            file.write(f"{book_id:<4} | {book['title']:<30} | {book['author']:<20} | {book['year']:<4} | {book['genre']:<15} | {book['rating']:>5.1f}\n")


def add_book(book_catalog):
    #Prompt the user for book details and add a new entry to the catalog
    book_id = f"{len(book_catalog) + 1:03}"
    title = input("Book title: ")
    author = input("Author: ")
    year = input("Year: ")
    genre = input("Genre: ")
    #Validate inputs (e.g., rating must be between 0 and 5)
    while True:
        try:
            rating = float(input("Rating: "))
            if rating >= 0 and rating <= 5:
                break
            else:
                print("Invalid rating. Must be between 0 and 5.")
        except ValueError:
            print("Invalid input. Enter a number")
    
    #Also save it to a file book_catalog.txt to ensures data persistence even when the program is closed.
    #data on book_catalog.txt should be formatted as table
    book_catalog[book_id] = {"title": title, "author": author, "year": int(year), "genre": genre, "rating": rating}
    save_book(book)

#Read from the book_catalog.txt file and display all books in a well-formatted table
#All columns are left adjusted except the column Rating is right adjusted. Vetical bar '|' should be aligned up for each column    
def view_book(book_catalog):
    try:
        with open(FILENAME, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No books found.")

#Allow users to search by title, author, or year. Display all matching results, format as the table that same as in the view all books.
def search_book(book_catalog, search_field, search_term):
    results = {
        key: value for key, value in book_catalog.items()
        if str(value.get(search_field, "")).lower() == search_term.lower()
    }
    print(results)


#Prompt the user for the book ID and update its details (you can change the rating or genre in this project).
def update_book(book_catalog):
    book_id = input("Enter Book ID to update details: ")
    if book_id in book_catalog:
        genre = input("Enter the updated Genre: ")
        rating = input("Enter the updated Rating: ")
        print
    else:
        print(f"{book_id} doesn't exist in the catalog.")


#Remove a book by its ID.
def delete_book(book_catalog):
    book_id = input("Enter Book ID to delete: ")
    if book_id in book_catalog:
        del book_catalog[book_id]
        print(f"{book_id} removed from catalog.")
    else:
        print(f"{book_id} doesn't exist in the catalog.")


#List the top 3 highest-rated books in descending order of rating, format as the table that same as in the view all books.
def top_rated(book_catalog):
    sorted_books = dict(sorted(book_catalog.items(), key=lambda x: x[1]['rating'], reverse=True)[:3])
    print("ID   | Title                            | Author             | Year | Genre          | Rating")
    for book_id, book in sorted_books.items():
        print(f"{book_id:<4} | {book['title']:<30} | {book['author']:<20} | {book['year']:<4} | {book['genre']:<15} | {book['rating']:>5.1f}")

#Save the catalog to a book_catalog.txt file for persistence.
def export_book(book_catalog):
    with open("book_catalog_export.txt", "w") as file:
        for book_id, book in book_catalog.items():
            file.write(f"{book_id} | {book['title']} | {book['author']} | {book['year']} | {book['genre']} | {book['rating']}\n")
    print("Book Catalog exported successfully!")

#Allow users to load data from a catalog book_catalog.txt and display
def import_book(book_catalog):
    try:
        with open("book_catalog_export.txt","r") as file:
            book_catalog = {}
            for line in file:
                parts = line.strip().split("|")
                book_catalog[parts[0]] = {
                    "title": parts[1],
                    "author": parts[2],
                    "year": int(parts[3]),
                    "genre": parts[4],
                    "rating": float(parts[5])
                }
            save_book(book_catalog)
            print("ID   | Title                            | Author             | Year | Genre          | Rating")
            for book_id, book in book_catalog.items():
                print(f"{book_id:<4} | {book['title']:<30} | {book['author']:<20} | {book['year']:<4} | {book['genre']:<15} | {book['rating']:>5.1f}")
    except FileNotFoundError:
        print("No export file found.")


def display_menu():
    print("The Book Catalog program")
    print()
    print("COMMAND MENU")
    print("add -  Add book")
    print("view - View All Books")
    print("search_by_title - Search for a Book by Title")
    print("search_by_author - Search for a Book by Author")
    print("search_by_year - Search for a Book by Year")
    print("update - Update a Book (rating or genre)")
    print("delete -  Delete book")
    print("top_rated - Top Rated Books")
    print("export - Export to Catalog")
    print("import - Import Catalog")
    print("exit - Exit program")
          

def main():
    display_menu()
    while True:
        command = input("Command: ").lower()
        if command == "add":
            add_book(book_catalog)
        elif command == "view":
            view_book(book_catalog)
        elif command == "search_by_title":
            search_book(book_catalog, "title", input("Enter title: "))
        elif command == "search_by_author":
            search_book(book_catalog, "author", input("Enter author: "))
        elif command == "search_by_year":
            search_book(book_catalog, "year", input("Enter year: "))
        elif command == "update":
            update_book(book_catalog)
        elif command == "delete":
            delete_book(book_catalog)
        elif command == "top_rated":
            top_rated(book_catalog)
        elif command == "export":
            export_book(book_catalog)
        elif command == "import":
            import_book(book_catalog)
        elif command == "exit":
            print("Goodbye!")
            break
        else:
            print("Unknown command. Please try again.")

if __name__ == "__main__":
    main()
