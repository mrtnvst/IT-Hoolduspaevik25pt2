import sys
from models.log_book import LogBook
from cli import run_cli

def main():
    book = LogBook()

    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        if command == "gui":
            import tkinter as tk
            from gui import LogBookApp
            root = tk.Tk()
            app = LogBookApp(root, book)
            root.mainloop()
        # Siia saab lisada list ja add kiirkäsud
    else:
        run_cli(book)

if __name__ == "__main__":
    main()