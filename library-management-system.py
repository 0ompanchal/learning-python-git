from abc import ABC, abstractmethod


# Inheritance: Book and Member inherit from LibraryItem
class LibraryItem(ABC):
    def __init__(self, item_id, name):
        self._id = item_id
        self._name = name

    # Abstraction: child classes must provide their own show_info() method
    @abstractmethod
    def show_info(self):
        pass

#class book  inherits the properties of libraryitem
class Book(LibraryItem):
    def __init__(self, book_id, title, author):
        super().__init__(book_id, title)
        self.author = author
        # Encapsulation: private attribute protects issue state
        self.__is_issued = False

    @property
    #returns boolean var
    def is_issued(self):
        return self.__is_issued

    def issue(self):
        self.__is_issued = True

    def return_book(self):
        self.__is_issued = False

    def show_info(self):
        if self.__is_issued:
            status = "issued"
        else :
            status = "available"


class Member(LibraryItem):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
        # Encapsulation: private list stores borrowed books safely
        self.__issued_books = []

    def borrow_book(self, book):
        self.__issued_books.append(book)

    def return_book(self, book):
        if book in self.__issued_books:
            self.__issued_books.remove(book)

    def show_info(self):
        print(f"Member {self._id}: {self._name}")


class Library:
    def __init__(self):
        # Encapsulation: internal data is hidden from outside
        self.__books = {}
        self.__members = {}

    def add_book(self, book_id, title, author):
        if book_id in self.__books:
            print("Book ID already exists")
        else:
            self.__books[book_id] = Book(book_id, title, author)
            print("Book added successfully")

    def register_member(self, member_id, name):
        if member_id in self.__members:
            print("Member ID already exists")
        else:
            self.__members[member_id] = Member(member_id, name)
            print("Member registered successfully")

    def issue_book(self, book_id, member_id):
        book = self.__books.get(book_id)
        member = self.__members.get(member_id)

        if not book:
            print("Book not found")
        elif not member:
            print("Member not found")
        elif book.is_issued:
            print("Book is already issued")
        else:
            book.issue()
            member.borrow_book(book)
            print("Book issued successfully")

    def return_book(self, book_id, member_id):
        book = self.__books.get(book_id)
        member = self.__members.get(member_id)

        if not book:
            print("Book not found")
        elif not member:
            print("Member not found")
        elif not book.is_issued:
            print("Book is not issued")
        else:
            book.return_book()
            member.return_book(book)
            print("Book returned successfully")

    def view_available_books(self):
        print("\nAvailable Books:")
        for book in self.__books.values():
            if not book.is_issued:
                book.show_info()

    def view_issued_books(self):
        print("\nIssued Books:")
        for book in self.__books.values():
            if book.is_issued:
                book.show_info()

    def show_all(self):
        # Polymorphism: same method name works for different objects
        for item in list(self.__books.values()) + list(self.__members.values()):
            item.show_info()


def main():
    library = Library()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Available Books")
        print("6. View Issued Books")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "1":
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(book_id, title, author)
        elif choice == "2":
            member_id = input("Member ID: ")
            name = input("Name: ")
            library.register_member(member_id, name)
        elif choice == "3":
            book_id = input("Book ID: ")
            member_id = input("Member ID: ")
            library.issue_book(book_id, member_id)
        elif choice == "4":
            book_id = input("Book ID: ")
            member_id = input("Member ID: ")
            library.return_book(book_id, member_id)
        elif choice == "5":
            library.view_available_books()
        elif choice == "6":
            library.view_issued_books()
        elif choice == "7":
            print("Exiting program")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()