
from api_integration import search_books

results = search_books("Harry Potter")

if results:
    for book in results:
        print("--------------------")
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Year:", book["year"])
else:
    print("No books found or API unavailable.")
