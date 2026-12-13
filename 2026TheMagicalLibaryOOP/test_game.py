
from game_logic import Player, Game

# Create the player
player1 = Player("Alex")

# Start the game
magical_game = Game(player1)

# Explore the room
magical_game.explore_room()

# Display player progress
magical_game.show_status()
