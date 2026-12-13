
# main.py
# Main entry point for The Magical Library

import tkinter as tk
from gui import MagicalLibraryGUI


def main():
    root = tk.Tk()
    app = MagicalLibraryGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
