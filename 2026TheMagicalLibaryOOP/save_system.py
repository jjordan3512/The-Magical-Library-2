
import json
import os


SAVE_FILE = "save_game.json"


def save_game(player, game):
    """Save the player's progress to a JSON file."""

    game_data = {
        "name": player.name,
        "points": player.points,
        "inventory": player.inventory,
        "current_room": game.current_room
    }

    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(game_data, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        print(f"Error saving game: {error}")
        return False


def load_game():
    """Load previously saved game progress."""

    if not os.path.exists(SAVE_FILE):
        return None

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            game_data = json.load(file)

        required_keys = {
            "name", "points", "inventory", "current_room"
        }

        if not isinstance(game_data, dict):
            return None

        if not required_keys.issubset(game_data):
            return None

        if not isinstance(game_data["name"], str):
            return None

        if not isinstance(game_data["points"], int):
            return None

        if not isinstance(game_data["inventory"], list):
            return None

        if not all(isinstance(item, str) for item in game_data["inventory"]):
            return None

        if not isinstance(game_data["current_room"], str):
            return None

        return game_data

    except (OSError, json.JSONDecodeError):
        return None
