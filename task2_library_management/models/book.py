from task2_library_management.utils.decorators import log_action


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def show_details(self):
        print(self)

    @log_action
    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print(f"You borrowed: {self.title}")
        else:
            print(f"Sorry, {self.title} is not available.")

    @log_action
    def return_book(self):
        self.is_available = True
        print(f"You returned: {self.title}")

    def get_borrow_info(self):
        return "Borrow period: 14 days"

    def __str__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f"Title: {self.title} | Author: {self.author} | Status: {status}"


class PrintedBook(Book):
    def __init__(self, title, author, shelf_number):
        super().__init__(title, author)
        self.shelf_number = shelf_number

    def get_borrow_info(self):
        return f"Printed book, shelf {self.shelf_number}. Borrow period: 14 days."


class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

    def get_borrow_info(self):
        return f"E-book, file size {self.file_size} MB. Online access available."