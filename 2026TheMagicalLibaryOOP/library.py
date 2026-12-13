
# library.py

# Import the Book class
from book import Book
from api_integration import search_books

class Library:
    """Manages the books in the Magical Library."""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a book to the library."""
        if isinstance(book, Book):
            self.books.append(book)
            return f"{book.title} has been added to the library."
        return "Error: Please add a valid Book object."

    def display_books(self):
        """Display all books in the library."""
        if not self.books:
            return "The library is currently empty."

        return "\n\n".join(
            book.display_info() for book in self.books
        )

    def search_book(self, title):
        """Search for a book by title."""
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        return None

    def remove_book(self, title):
        """Remove a book by title."""
        book = self.search_book(title)

        if book:
            self.books.remove(book)
            return f"{title} has been removed."

        return f"{title} was not found."

    
   
    def search_online(self, title):
        """Search online and return book information."""

        results = search_books(title)

        if not results:
            return "No online books found."

        output = []

        for book_data in results:
            book_info = (
                "----------------------------\n"
                f"Title: {book_data['title']}\n"
                f"Author: {book_data['author']}\n"
                f"Year: {book_data['year']}\n"
            )

            output.append(book_info)

        return "\n".join(output)

    
def search_online_data(self, title):
    """Return actual book data from the Open Library API."""

    results = search_books(title)

    return results

