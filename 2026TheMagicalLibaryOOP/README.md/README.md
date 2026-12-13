# The Magical Library

## Project Description

The Magical Library is a Python-based adventure game that combines object-oriented programming, a graphical user interface, and an external book-search API.

Players explore a magical library, discover books, collect items, and earn points. The project uses the Open Library API to retrieve real book information.

## Features

- Graphical user interface built with Tkinter.
- Object-oriented programming using Python classes.
- Book management and searching.
- External book searches using the Open Library API.
- Player points and inventory system.
- Interactive magical adventure.

## Technologies Used

- Python 3
- Tkinter
- Requests
- Open Library API
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
2026TheMagicalLibaryOOP/
│
├── book.py
├── library.py
├── game_logic.py
├── gui.py
├── api_integration.py
├── test_api.py
├── requirements.txt
└── README.md
```

## Installation

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Install the required dependency:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command in the project terminal:

```bash
python gui.py
```

## External API Integration

The project uses the Open Library Search API to retrieve book information, including titles, authors, and publication years.

The API allows players to explore real books and connects external data with the magical library experience.

## Future Improvements

- Expand the adventure with multiple rooms.
- Add additional book discoveries and rewards.
- Improve automated testing.
- Add more interactive game outcomes.

## Author

Created as a Python programming project for MS539 Programming Concepts.

## API Credentials and Security

### Open Library API

The Magical Library currently uses the Open Library Search API to retrieve book information.

The Open Library Search API endpoint used by this project does not require an API key or authentication credential.

### Providing Your Own API Credential

If a future version of this project uses an external API that requires authentication, users should provide their own API credential.

Follow these steps:

1. Obtain an API key from the external API provider.
2. Create a `.env` file in the main project directory.
3. Add your credential to the `.env` file using the variable name specified by the API integration.

Example:

```text
API_KEY=your_own_api_key_here
```

4. Install the required environment-variable package if the project uses it:

```bash
pip install python-dotenv
```

5. Load the credential in Python using environment variables rather than placing it directly in the source code.

Example:

```python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")
```

### Security Guidelines

- Never publish active API keys in Python source code.
- Never place real API keys in README files.
- Never include credentials in screenshots.
- Never commit `.env` files to GitHub.
- Keep `.env` listed in `.gitignore`.
- Use your own API credentials instead of sharing another user's key.
- If a credential is accidentally committed, treat it as compromised, revoke or replace it with the provider, and remove it from the repository history where appropriate.

**Important:** The current Open Library integration does not require an API key. The credential instructions above apply to future integrations that require authentication.