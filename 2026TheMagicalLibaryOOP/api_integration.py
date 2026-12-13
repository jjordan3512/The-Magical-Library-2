
# api_integration.py

import requests


def search_books(title):
    """Search for books using the Open Library API."""

    url = "https://openlibrary.org/search.json"

    parameters = {
        "title": title,
        "limit": 5
    }

    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        books = data.get("docs", [])

        results = []

        for book in books:
            results.append({
                "title": book.get("title", "Unknown"),
                "author": book.get("author_name", ["Unknown"])[0],
                "year": book.get("first_publish_year", "Unknown")
            })

        return results

    except requests.RequestException as error:
        print("API connection error:", error)
        return []
