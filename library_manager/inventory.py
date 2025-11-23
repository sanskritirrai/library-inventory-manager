import json
from pathlib import Path
from typing import List, Optional
import logging

from .book import Book

logger = logging.getLogger(__name__)

class LibraryInventory:
    def __init__(self, data_file: Path):
        self.data_file = Path(data_file)
        self.books: List[Book] = []
        # attempt to load existing catalog
        self.load()

    def add_book(self, book: Book) -> None:
        if any(b.isbn == book.isbn for b in self.books):
            logger.info("Book with ISBN %s already exists. Skipping add.", book.isbn)
            raise ValueError(f"Book with ISBN {book.isbn} already exists.")
        self.books.append(book)
        logger.info("Added book: %s", book)

    def search_by_title(self, title_query: str) -> List[Book]:
        q = title_query.strip().lower()
        results = [b for b in self.books if q in b.title.lower()]
        logger.info("search_by_title(%s): %d results", title_query, len(results))
        return results

    def search_by_isbn(self, isbn: str) -> Optional[Book]:
        isbn_s = isbn.strip()
        for b in self.books:
            if b.isbn == isbn_s:
                logger.info("search_by_isbn(%s): found", isbn)
                return b
        logger.info("search_by_isbn(%s): not found", isbn)
        return None

    def display_all(self) -> List[Book]:
        return list(self.books)

    # Persistence methods
    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        try:
            with self.data_file.open("w", encoding="utf-8") as f:
                json.dump([b.to_dict() for b in self.books], f, indent=2, ensure_ascii=False)
            logger.info("Saved %d books to %s", len(self.books), self.data_file)
        except Exception as e:
            logger.error("Failed to save catalog: %s", e)
            raise

    def load(self) -> None:
        if not self.data_file.exists():
            logger.info("Data file %s does not exist; starting with empty inventory.", self.data_file)
            self.books = []
            return
        try:
            with self.data_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
            self.books = [Book(**item) for item in data]
            logger.info("Loaded %d books from %s", len(self.books), self.data_file)
        except json.JSONDecodeError:
            logger.error("JSON decode error when reading %s; starting with empty inventory.", self.data_file)
            self.books = []
        except Exception as e:
            logger.error("Unexpected error when loading %s: %s", self.data_file, e)
            self.books = []

    # Convenience actions
    def issue_book(self, isbn: str) -> bool:
        book = self.search_by_isbn(isbn)
        if not book:
            raise LookupError("No book with that ISBN.")
        if book.issue():
            logger.info("Book issued: %s", isbn)
            return True
        logger.info("Book already issued: %s", isbn)
        return False

    def return_book(self, isbn: str) -> bool:
        book = self.search_by_isbn(isbn)
        if not book:
            raise LookupError("No book with that ISBN.")
        if book.return_book():
            logger.info("Book returned: %s", isbn)
            return True
        logger.info("Book was not issued: %s", isbn)
        return False
