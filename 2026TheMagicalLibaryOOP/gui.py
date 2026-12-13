
# gui.py

import tkinter as tk
from tkinter import messagebox

from library import Library
from game_logic import Player, Game
from save_system import save_game, load_game


class MagicalLibraryGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("The Magical Library")
        self.root.geometry("750x850")
        self.root.configure(bg="#183B2B")

        # Create library, player, and game
        self.library = Library()
        self.player = Player("Alex")
        self.game = Game(self.player)

        # Restore saved progress
        saved_data = load_game()

        if saved_data:
            self.player.name = saved_data["name"]
            self.player.points = saved_data["points"]
            self.player.inventory = saved_data["inventory"]
            self.game.current_room = saved_data["current_room"]

        # Welcome heading
        self.title_label = tk.Label(
            root,
            text="Welcome to The Magical Library",
            font=("Georgia", 22, "bold"),
            bg="#183B2B",
            fg="white"
        )
        self.title_label.pack(pady=15)

        # Player dashboard
        self.player_label = tk.Label(
            root,
            text=f"Player: {self.player.name}",
            font=("Arial", 12, "bold"),
            bg="#183B2B",
            fg="white"
        )
        self.player_label.pack(pady=4)

        # Points dashboard
        self.points_label = tk.Label(
            root,
            text=f"Points: {self.player.points}",
            font=("Arial", 12),
            bg="#183B2B",
            fg="white"
        )
        self.points_label.pack(pady=4)

        # Inventory dashboard
        inventory_text = (
            ", ".join(self.player.inventory)
            if self.player.inventory
            else "Empty"
        )

        self.inventory_label = tk.Label(
            root,
            text=f"Inventory: {inventory_text}",
            font=("Arial", 12),
            bg="#183B2B",
            fg="white",
            wraplength=650
        )
        self.inventory_label.pack(pady=4)

        # Room information
        self.room_label = tk.Label(
            root,
            text=f"Current Location: {self.game.current_room}",
            font=("Georgia", 12, "bold"),
            bg="#183B2B",
            fg="#D4AF37"
        )
        self.room_label.pack(pady=8)

        # Interactive Library Rooms
        rooms_label = tk.Label(
            root,
            text="Choose Your Magical Destination",
            font=("Georgia", 16, "bold"),
            bg="#183B2B",
            fg="white"
        )
        rooms_label.pack(pady=8)

        rooms = self.game.get_rooms()

        for room in rooms:
            room_button = tk.Button(
                root,
                text=room,
                font=("Georgia", 11, "bold"),
                bg="#D4AF37",
                fg="#183B2B",
                width=25,
                command=lambda selected_room=room:
                    self.enter_library_room(selected_room)
            )
            room_button.pack(pady=3)

        # Search instructions
        self.search_label = tk.Label(
            root,
            text="Discover your next magical book!",
            font=("Arial", 12),
            bg="#183B2B",
            fg="white"
        )
        self.search_label.pack(pady=8)

        # Search field
        self.search_entry = tk.Entry(
            root,
            font=("Arial", 14),
            width=35
        )
        self.search_entry.pack(pady=5)

        # Search button
        self.search_button = tk.Button(
            root,
            text="Search Online Books",
            font=("Arial", 12, "bold"),
            command=self.search_books
        )
        self.search_button.pack(pady=4)

        # Results display
        self.results_box = tk.Text(
            root,
            height=5,
            width=65,
            font=("Arial", 10)
        )
        self.results_box.pack(pady=5)

        # Online discovery button
        self.discover_button = tk.Button(
            root,
            text="Discover Online Book",
            font=("Arial", 12, "bold"),
            command=self.discover_online_book
        )
        self.discover_button.pack(pady=3)

        # Save button
        self.save_button = tk.Button(
            root,
            text="Save Game",
            font=("Arial", 12, "bold"),
            command=self.save_progress
        )
        self.save_button.pack(pady=3)

        # Load button
        self.load_button = tk.Button(
            root,
            text="Load Game",
            font=("Arial", 12, "bold"),
            command=self.load_progress
        )
        self.load_button.pack(pady=3)

        # Start flying magical objects
        self.create_flying_objects()

    def update_dashboard(self):
        """Refresh player information."""

        self.player_label.config(
            text=f"Player: {self.player.name}"
        )

        self.points_label.config(
            text=f"Points: {self.player.points}"
        )

        inventory_text = (
            ", ".join(self.player.inventory)
            if self.player.inventory
            else "Empty"
        )

        self.inventory_label.config(
            text=f"Inventory: {inventory_text}"
        )

        self.room_label.config(
            text=f"Current Location: {self.game.current_room}"
        )

    def enter_library_room(self, room_name):
        """Allow Alex to enter and explore a magical room."""

        description = self.game.enter_room(room_name)

        self.update_dashboard()

        # Save the player's new location
        save_game(self.player, self.game)

        explore = messagebox.askyesno(
            room_name,
            f"Welcome to the {room_name}!\n\n"
            f"{description}\n\n"
            "Would you like to explore and collect a reward?"
        )

        if not explore:
            return

        room = self.game.rooms[room_name]
        item = room["item"]
        points = room["points"]

        if item in self.player.inventory:
            messagebox.showinfo(
                "Already Discovered",
                f"Alex has already discovered the {item}!"
            )
            return

        # Award points and collect the room reward
        self.player.earn_points(points)
        self.player.collect_item(item)

        self.update_dashboard()

        # Save updated progress
        saved = save_game(self.player, self.game)

        messagebox.showinfo(
            "Magical Discovery!",
            f"Congratulations, Alex!\n\n"
            f"You discovered: {item}\n"
            f"You earned {points} points!\n\n"
            f"Current Score: {self.player.points}"
        )

        if not saved:
            messagebox.showwarning(
                "Save Warning",
                "Your discovery was made, but progress "
                "could not be saved."
            )

    def explore_adventure(self):
        """Explore the magical library."""

        if "Ancient Book" not in self.player.inventory:

            self.player.earn_points(10)
            self.player.collect_item("Ancient Book")

            self.update_dashboard()

            messagebox.showinfo(
                "Magical Discovery",
                "You discovered an Ancient Book "
                "and earned 10 points!"
            )

            save_game(self.player, self.game)

        else:
            messagebox.showinfo(
                "Magical Discovery",
                "You already collected the Ancient Book!"
            )

    def search_books(self):
        """Search for books using the online API."""

        title = self.search_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Missing Title",
                "Please enter a book title."
            )
            return

        self.results_box.delete("1.0", tk.END)
        self.results_box.insert(
            tk.END,
            "Searching the magical library...\n"
        )

        self.root.update_idletasks()

        try:
            results = self.library.search_online(title)

            self.results_box.delete("1.0", tk.END)
            self.results_box.insert(tk.END, str(results))

        except Exception as error:
            messagebox.showerror(
                "Search Error",
                str(error)
            )

    def discover_online_book(self):
        """Discover an actual book using Open Library."""

        title = self.search_entry.get().strip()

        if not title:
            messagebox.showwarning(
                "Missing Book",
                "Please enter a book title first."
            )
            return

        try:
            results = self.library.search_online_data(title)

            if not results:
                messagebox.showinfo(
                    "No Discovery",
                    "No books were found. Try another title."
                )
                return

            discovered_book = results[0]
            book_title = discovered_book.get("title")
            author = discovered_book.get(
                "author", "Unknown author"
            )

            if not book_title:
                messagebox.showinfo(
                    "Invalid Book",
                    "No valid book title was returned."
                )
                return

            inventory_item = f"Book: {book_title}"

            if inventory_item in self.player.inventory:
                messagebox.showinfo(
                    "Already Discovered",
                    "You already collected this book!"
                )
                return

            self.player.earn_points(5)
            self.player.collect_item(inventory_item)

            self.update_dashboard()

            saved = save_game(self.player, self.game)

            messagebox.showinfo(
                "Magical Discovery",
                f"You discovered: {book_title}\n"
                f"Author: {author}\n"
                "You earned 5 points!"
            )

            if not saved:
                messagebox.showwarning(
                    "Save Warning",
                    "Your progress could not be saved."
                )

        except Exception as error:
            messagebox.showerror(
                "Discovery Error",
                str(error)
            )

    def save_progress(self):
        """Save the current game progress."""

        if save_game(self.player, self.game):
            messagebox.showinfo(
                "Game Saved",
                "Your magical adventure has been saved!"
            )
        else:
            messagebox.showerror(
                "Save Error",
                "Your game could not be saved."
            )

    def load_progress(self):
        """Load saved game progress."""

        saved_data = load_game()

        if saved_data is None:
            messagebox.showinfo(
                "No Saved Game",
                "No saved game was found."
            )
            return

        self.player.name = saved_data["name"]
        self.player.points = saved_data["points"]
        self.player.inventory = saved_data["inventory"]
        self.game.current_room = saved_data["current_room"]

        self.update_dashboard()

        messagebox.showinfo(
            "Game Loaded",
            "Your previous progress has been restored!"
        )

    def create_flying_objects(self):
        """Create and start the animated magical objects."""

        self.canvas = tk.Canvas(
            self.root,
            bg="#183B2B",
            highlightthickness=0,
            height=70
        )

        self.canvas.pack(fill="x", side="bottom")

        self.flying_objects = []

        symbols = ["✨", "⭐", "🔑", "📖", "🔮"]

        for i in range(10):
            x = 40 + (i * 65)
            y = 20 + (i % 3) * 15

            obj = self.canvas.create_text(
                x,
                y,
                text=symbols[i % len(symbols)],
                font=("Arial", 18)
            )

            self.flying_objects.append(obj)

        self.animate_flying_objects()

    def animate_flying_objects(self):
        """Move each magical object across the canvas."""

        for obj in self.flying_objects:
            self.canvas.move(obj, 2, 0)

            x, y = self.canvas.coords(obj)

            if x > self.canvas.winfo_width():
                self.canvas.coords(obj, -20, y)

        self.root.after(80, self.animate_flying_objects)


def main():
    root = tk.Tk()
    app = MagicalLibraryGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
