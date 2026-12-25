# main.py
from models import Book, Member, Magazine, DVD  # also import Magazine, DVD

book = Book("Python 101", 101, "A. Rao")
magazine = Magazine("Python Monthly", 102, 1)
dvd = DVD("Python Basics", 103, 45)
fourth_book = Book("Python Advanced", 104, "A. Rao")

alice = Member("Alice", 101)
bob = Member("Bob", 102)

try:
    print(book.__available)
except AttributeError as e:
    print("Cannot read book.__available directly:", e)
print("Book available via is_available():", book.is_available())

try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    alice.borrow(book)
except ValueError as e:
    print("Could not borrow item:", e)

try:
    bob.borrow(book)
    print("Bob borrowed:", book.describe())
except ValueError as e:
    print("Could not borrow item:", e)

try:
    alice.borrow(magazine)
    print("Alice borrowed:", magazine.describe())
    alice.borrow(dvd)
    print("Alice borrowed:", dvd.describe())
    alice.borrow(fourth_book)
except ValueError as e:
    print("Could not borrow item:", e)

try:
    late_fee = alice.return_item(book, days_late=3)
    print("Alice returned the book; late fee: Rs", late_fee)
    bob.return_item(book)
except ValueError as e:
    print("Could not return item:", e)

items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("Total items created:", Book.total_items)