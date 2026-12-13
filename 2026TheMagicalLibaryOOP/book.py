
# book.py

class Book:
    """
    Represents a book inside the Magical Library.
    """

    def __init__(self, title, author, genre, description=""):
        # Book attributes
        self.title = title
        self.author = author
        self.genre = genre
        self.description = description
        self.is_available = True

    def display_info(self):
        """Display information about the book."""
        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Genre: {self.genre}\n"
            f"Description: {self.description}\n"
            f"Available: {self.is_available}"
        )

    def borrow_book(self):
        """Borrow the book if it is available."""
        if self.is_available:
            self.is_available = False
            return f"You borrowed {self.title}!"
        return f"{self.title} is already borrowed."

    def return_book(self):
        """Return a borrowed book."""
        if not self.is_available:
            self.is_available = True
            return f"You returned {self.title}!"
        return f"{self.title} is already available."
