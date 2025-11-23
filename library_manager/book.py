from dataclasses import dataclass, asdict

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    status: str = "available"  # "available" or "issued"

    def __post_init__(self):
        # normalize small things
        self.title = self.title.strip()
        self.author = self.author.strip()
        self.isbn = str(self.isbn).strip()

    def __str__(self) -> str:
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"

    def to_dict(self) -> dict:
        """Return dict suitable for JSON serialization."""
        return asdict(self)

    def is_available(self) -> bool:
        return self.status == "available"

    def issue(self) -> bool:
        """Issue the book if available. Return True if successful."""
        if self.is_available():
            self.status = "issued"
            return True
        return False

    def return_book(self) -> bool:
        """Return the book if currently issued. Return True if successful."""
        if not self.is_available():
            self.status = "available"
            return True
        return False
