"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

# Library Management System

library = []

def add_book(id, title, author, **kwargs):
    """Add a new book into the library with optional details."""
    book = {
        "id": id,
        "title": title,
        "author": author,
        "available": True
    }
    # Add optional details like year, genre, etc.
    book.update(kwargs)
    library.append(book)
    return f"Book '{title}' added successfully!"

def search_books(*args):
    """Search for books by multiple keywords in title or author."""
    results = []
    for book in library:
        if any(keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower() for keyword in args):
            results.append(book)
    return results if results else "No books found."

def borrow_book(book_id):
    """Borrow a book if available."""
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f"You borrowed '{book['title']}'."
            else:
                return f"Book '{book['title']}' not available."
    return "Book not found."

def return_book(book_id):
    """Return a borrowed book."""
    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                return f"You returned '{book['title']}'."
            else:
                return f"Book '{book['title']}' was not borrowed."
    return "Book not found."



print(add_book(1, "Physics", "Chikenan Raymond", year=2022, genre="Physical Sciences"))
print(add_book(2, "Data Science 101", "Jane Smith", genre="Data Science"))

print(search_books("Quantum Physics", "Albert Eistein"))

print(borrow_book(1))
print(borrow_book(1))

print(return_book(1))

