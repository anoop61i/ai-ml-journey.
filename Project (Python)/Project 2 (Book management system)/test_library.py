import pytest

from library import Book, BookNotAvailableError, Library, Member, Student, Teacher


def make_library():
    library = Library()
    library.add_book(Book("Python", "Guido"))
    return library


def test_book():
    assert Book("A", "B").available


def test_members():
    assert Member("A").books == []
    assert Student("A").limit == 3
    assert Teacher("B").limit == 5


def test_borrow_and_return():
    library, ankit = make_library(), Student("Ankit")
    library.borrow_book(ankit, "Python")
    assert not library.books["Python"].available
    library.return_book(ankit, "Python")
    assert library.books["Python"].available


def test_exception():
    library = make_library()
    library.borrow_book(Student("Ankit"), "Python")
    with pytest.raises(BookNotAvailableError):
        library.borrow_book(Teacher("Ravi"), "Python")


def test_save_and_load(tmp_path):
    library = make_library()
    library.borrow_book(Student("Ankit"), "Python")
    library.save(tmp_path / "data.json")
    loaded = Library()
    loaded.load(tmp_path / "data.json")
    assert loaded.members["Ankit"].books == ["Python"]