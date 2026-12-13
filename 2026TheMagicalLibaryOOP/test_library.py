
from book import Book
from library import Library

# Create our library
my_library = Library()

# Create two books
book1 = Book(
    "The Whispering Compass",
    "Alex Jordan",
    "Adventure"
)

book2 = Book(
    "The Magical Garden",
    "Sarah James",
    "Fantasy"
)

# Add books
print(my_library.add_book(book1))
print(my_library.add_book(book2))

# Display books
print(my_library.display_books())

# Search for a book
found_book = my_library.search_book("The Whispering Compass")

if found_book:
    print("Book found:", found_book.title)

# Remove a book
print(my_library.remove_book("The Magical Garden"))
