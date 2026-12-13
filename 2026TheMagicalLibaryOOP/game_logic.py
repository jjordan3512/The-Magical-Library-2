
# game_logic.py

class Player:
    """Represents the player in the magical adventure."""

    def __init__(self, name):
        self.name = name
        self.points = 0
        self.inventory = []

    def earn_points(self, amount):
        self.points += amount
        return f"You earned {amount} points!"

    def collect_item(self, item):
        self.inventory.append(item)
        return f"You collected: {item}"



class Game:
    """Controls the Magical Library adventure."""

    def __init__(self, player):
        self.player = player
        self.current_room = "Entrance"

        # Four interactive library rooms
        self.rooms = {
            "Mystery Room": {
                "description": "A mysterious room filled with hidden clues and secret passages.",
                "item": "Mystery Key",
                "points": 15
            },
            "Ancient Library": {
                "description": "An ancient library filled with magical books and forgotten knowledge.",
                "item": "Ancient Book",
                "points": 10
            },
            "Secret Garden": {
                "description": "A beautiful garden filled with glowing flowers and hidden treasures.",
                "item": "Magic Flower",
                "points": 15
            },
            "Enchanted Study": {
                "description": "A magical study containing potions, spell books, and mysterious objects.",
                "item": "Magic Potion",
                "points": 20
            }
        }

    def get_rooms(self):
        """Return the available rooms."""
        return list(self.rooms.keys())

    def enter_room(self, room_name):
        """Move the player into a selected room."""
        if room_name not in self.rooms:
            return "This room does not exist."

        self.current_room = room_name
        return self.rooms[room_name]["description"]

    def explore_room(self):
        """Explore the current room and collect its reward."""
        if self.current_room not in self.rooms:
            return "Please select a room to explore."

        room = self.rooms[self.current_room]

        print(f"\nWelcome, {self.player.name}!")
        print(f"You are exploring the {self.current_room}.")
        print(room["description"])

        print("\n1. Explore and collect the reward")
        print("2. Leave the room")

        choice = input("Enter your choice (1 or 2): ")

        if choice == "1":
            item = room["item"]

            if item in self.player.inventory:
                print("You have already collected this room's reward!")
            else:
                print(self.player.earn_points(room["points"]))
                print(self.player.collect_item(item))

        elif choice == "2":
            print("You leave the room.")

        else:
            print("Invalid choice. Please try again.")

    def show_status(self):
        """Display player information."""
        print("\n--- PLAYER STATUS ---")
        print("Name:", self.player.name)
        print("Points:", self.player.points)
        print("Current Room:", self.current_room)
        print("Inventory:", self.player.inventory)
