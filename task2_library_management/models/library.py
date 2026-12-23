class BookNotFoundError(Exception):
    pass


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"{book.title} added to the library.")

    def show_books(self):
        if not self.books:
            print("No books are available.")
        else:
            for book in self.books:
                book.show_details()
                print("-" * 25)

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        raise BookNotFoundError(f"Book '{title}' was not found.")

    def __iter__(self):
        return iter(self.books)

    def available_books(self):
        for book in self.books:
            if book.is_available:
                yield book