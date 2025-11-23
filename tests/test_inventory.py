import unittest
from pathlib import Path
import tempfile
from library_manager import LibraryInventory, Book

class InventoryTestCase(unittest.TestCase):
    def setUp(self):
        # use a temporary file for persistence to avoid clobbering real data
        self.tempfile = Path(tempfile.mktemp(suffix=".json"))
        self.inv = LibraryInventory(self.tempfile)

    def tearDown(self):
        if self.tempfile.exists():
            self.tempfile.unlink()

    def test_add_and_search(self):
        b = Book("My Book", "Author A", "ISBN123")
        self.inv.add_book(b)
        found = self.inv.search_by_isbn("ISBN123")
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "My Book")

    def test_issue_and_return(self):
        b = Book("Another", "A", "ISBNX")
        self.inv.add_book(b)
        self.assertTrue(self.inv.issue_book("ISBNX"))
        book = self.inv.search_by_isbn("ISBNX")
        self.assertFalse(book.is_available())
        self.assertTrue(self.inv.return_book("ISBNX"))
        self.assertTrue(book.is_available())

    def test_save_load(self):
        b = Book("Persistent", "P", "P123")
        self.inv.add_book(b)
        self.inv.save()
        # create new inventory with same file
        new_inv = LibraryInventory(self.tempfile)
        self.assertIsNotNone(new_inv.search_by_isbn("P123"))

if __name__ == "__main__":
    unittest.main()
