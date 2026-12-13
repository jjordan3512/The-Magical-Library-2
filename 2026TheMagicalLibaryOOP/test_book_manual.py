
from book import Book

# Create a book
my_book = Book(
    "The Whispering Compass",
    "Alex Jordan",
    "Adventure",
    "A magical journey of discovery."
)

# Display book information
print(my_book.display_info())

# Borrow the book
print(my_book.borrow_book())

# Return the book
print(my_book.return_book())
