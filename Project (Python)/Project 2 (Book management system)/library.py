import json
import os


class BookNotAvailableError(Exception):
    pass


class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available


class Member:
    limit = 2

    def __init__(self, name, books=None):
        self.name = name
        self.books = books or []


class Student(Member):
    limit = 3


class Teacher(Member):
    limit = 5


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        if book.title in self.books:
            raise BookNotAvailableError("Book already added")
        self.books[book.title] = book

    def borrow_book(self, member, title):
        book = self.books.get(title)
        if not book or not book.available or len(member.books) >= member.limit:
            raise BookNotAvailableError("Cannot borrow this book")
        book.available = False
        member.books.append(title)
        self.members[member.name] = member

    def return_book(self, member, title):
        if title not in member.books:
            raise BookNotAvailableError("You did not borrow this book")
        member.books.remove(title)
        self.books[title].available = True

    def save(self, path="library.json"):
        data = {
            "books": [vars(b) for b in self.books.values()],
            "members": [[type(m).__name__, m.name, m.books] for m in self.members.values()],
        }
        with open(path, "w") as f:
            json.dump(data, f)

    def load(self, path="library.json"):
        if not os.path.exists(path):
            return
        with open(path) as f:
            data = json.load(f)
        for b in data["books"]:
            self.add_book(Book(**b))
        for kind, name, books in data["members"]:
            cls = Teacher if kind == "Teacher" else Student
            self.members[name] = cls(name, books)


def main():
    library = Library()
    library.load()
    while True:
        choice = input("\n1.Add 2.Borrow 3.Return 4.Quit: ")
        if choice == "4":
            break
        if choice not in ("1", "2", "3"):
            print("Wrong choice")
            continue
        title = input("Title: ").strip()
        if not title:
            print("Title cannot be empty")
            continue
        try:
            if choice == "1":
                library.add_book(Book(title, input("Author: ")))
            else:
                name = input("Name: ").strip()
                if not name:
                    print("Name cannot be empty")
                    continue
                member = library.members.get(name)
                if not member:
                    teacher = input("Teacher? (y/n): ") == "y"
                    member = Teacher(name) if teacher else Student(name)
                if choice == "2":
                    library.borrow_book(member, title)
                else:
                    library.return_book(member, title)
            library.save()
            print("Done")
        except BookNotAvailableError as error:
            print(error)


if __name__ == "__main__":
    main()