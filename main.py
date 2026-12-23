from task2_library_management.models.book import PrintedBook, EBook
from task2_library_management.models.library import Library, BookNotFoundError
from task2_library_management.models.member import Member

book1 = PrintedBook("Python Basics", "Deva", "A-101")
book2 = EBook("Django for Beginners", "William Vincent", 5)

library = Library()

library.add_book(book1)
library.add_book(book2)

member1 = Member("Deva", "M-001")

print("\n--- Member Details ---")
print(f"Name: {member1.name}")
print(f"Member ID: {member1.member_id}")
print(f"Role: {member1.get_role()}")

print("\n--- All Books ---")
library.show_books()

print("\n--- Polymorphism Example ---")
print(book1.get_borrow_info())
print(book2.get_borrow_info())

print("\n--- Borrowing a Book ---")
book1.borrow_book()

print("\n--- Encapsulation Example ---")
member1.add_fine(100)
print(f"Pending fine: {member1.get_fine_amount()}")
member1.pay_fine(50)
print(f"Remaining fine: {member1.get_fine_amount()}")

print("\n--- Iterator Example ---")
for book in library:
    print(book)

print("\n--- Generator Example: Available Books ---")
for book in library.available_books():
    print(book)

print("\n--- Exception Handling Example ---")
try:
    found_book = library.find_book("Java Basics")
    print(found_book)
except BookNotFoundError as error:
    print(error)