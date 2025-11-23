import logging
from pathlib import Path
from library_manager import Book, LibraryInventory

# Configure root logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("library-cli")

DATA_FILE = Path("data") / "catalog.json"

def input_nonempty(prompt: str) -> str:
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Input cannot be empty. Please try again.")

def main_menu() -> None:
    inv = LibraryInventory(DATA_FILE)

    menu = (
        "\nLibrary Inventory Manager - Menu\n"
        "1. Add Book\n"
        "2. Issue Book\n"
        "3. Return Book\n"
        "4. View All Books\n"
        "5. Search by Title\n"
        "6. Search by ISBN\n"
        "7. Save Catalog\n"
        "8. Exit\n"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-8): ").strip()
        try:
            if choice == "1":
                title = input_nonempty("Title: ")
                author = input_nonempty("Author: ")
                isbn = input_nonempty("ISBN: ")
                try:
                    book = Book(title=title, author=author, isbn=isbn)
                    inv.add_book(book)
                    print("Book added.")
                except ValueError as e:
                    print("Error:", e)

            elif choice == "2":
                isbn = input_nonempty("ISBN to issue: ")
                try:
                    if inv.issue_book(isbn):
                        print("Book issued successfully.")
                    else:
                        print("Book is already issued.")
                except LookupError as e:
                    print("Error:", e)

            elif choice == "3":
                isbn = input_nonempty("ISBN to return: ")
                try:
                    if inv.return_book(isbn):
                        print("Book returned successfully.")
                    else:
                        print("Book was not issued.")
                except LookupError as e:
                    print("Error:", e)

            elif choice == "4":
                books = inv.display_all()
                if not books:
                    print("No books in catalog.")
                else:
                    print(f"\nCatalog ({len(books)} books):")
                    for b in books:
                        print("-", b)

            elif choice == "5":
                q = input_nonempty("Search title (substring): ")
                results = inv.search_by_title(q)
                if not results:
                    print("No matches.")
                else:
                    for b in results:
                        print("-", b)

            elif choice == "6":
                isbn = input_nonempty("ISBN: ")
                b = inv.search_by_isbn(isbn)
                if b:
                    print(b)
                else:
                    print("No book found with that ISBN.")

            elif choice == "7":
                try:
                    inv.save()
                    print("Catalog saved.")
                except Exception as e:
                    print("Failed to save:", e)

            elif choice == "8":
                # Save before exit
                try:
                    inv.save()
                    print("Catalog saved. Goodbye.")
                except Exception as e:
                    print("Could not save before exit:", e)
                break

            else:
                print("Invalid choice. Enter a number between 1 and 8.")

        except Exception as e:
            # Catch unforeseen exceptions so program doesn't crash
            logger.exception("An unexpected error occurred: %s", e)
            print("An unexpected error occurred. Check logs for details.")

if __name__ == "__main__":
    main_menu()