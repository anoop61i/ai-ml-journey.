# Project 2: Library Management System

## 1. Project Definition

A **Library Management System** is a Python-based project that manages books, library members, and book borrowing and returning operations.

The main purpose of this project is to simplify library management by allowing users to add books, borrow available books, and return borrowed books.

The project uses Object-Oriented Programming (OOP) concepts such as classes, objects, inheritance, and custom exceptions. It also uses JSON file handling to save and load library data so that information is not lost when the program closes.

## 2. Project Objectives

- Create classes for books, members, and library management.
- Implement Object-Oriented Programming concepts.
- Use inheritance to create different types of members, such as Students and Teachers.
- Set different borrowing limits for students and teachers.
- Add new books to the library.
- Allow members to borrow and return books.
- Prevent borrowing unavailable books.
- Handle errors using custom exceptions.
- Save and load library data using JSON files.
- Test classes and their functionality using Pytest.

## 3. Technologies Used

- **Python:** Main programming language.
- **OOP (Object-Oriented Programming):** Organize the project using classes and objects.
- **Inheritance:** Create Student and Teacher classes from the Member class.
- **JSON:** Store and retrieve library data.
- **OS Module:** Check whether the JSON data file exists.
- **Exception Handling:** Handle errors during book borrowing and returning.
- **Pytest:** Test the functionality of the project.

## 4. Project Structure

```text
Project 2 (Library Management System)
│
├── Src
│   ├── __init__.py
│   └── library.py
│
├── Test
│   └── test_library.py
│
├── library.json
└── README.md
```

## 5. Features

1. Adds new books with their titles and authors.
2. Maintains a collection of books in the library.
3. Supports different types of members: Students and Teachers.
4. Applies different borrowing limits to different members.
5. Allows members to borrow available books.
6. Allows members to return previously borrowed books.
7. Prevents borrowing books that are unavailable.
8. Uses custom exceptions to handle library-related errors.
9. Saves book and member information in a JSON file.
10. Loads previously saved library data when the program starts.
11. Includes automated testing using Pytest.

## 6. How to Run the Project

### Step 1: Install Pytest

```bash
pip install pytest
```

### Step 2: Run the Library Management System

```bash
python Src/library.py
```

### Step 3: Run Unit Tests

```bash
python -m pytest Test/test_library.py -v
```

## 7. Data Storage

The project uses a JSON file named `library.json` to store library information.

It stores:

- **Books:** Book titles, authors, and availability status.
- **Members:** Member names, member types, and borrowed books.

The saved data is loaded automatically when the program starts, allowing the library to maintain its information between executions.

## 8. Learning Outcomes

Through this project, I learned:

- Classes and Objects in Python.
- Constructors (`__init__`).
- Class Attributes.
- Inheritance.
- Method Implementation.
- Lists and Dictionaries.
- JSON File Handling.
- File Handling using Python.
- Exception Handling.
- Creating Custom Exceptions.
- Working with the OS Module.
- Unit Testing using Pytest.

## 9. Conclusion

The Library Management System project demonstrates how Python can be used to develop a simple library management application using Object-Oriented Programming.

It combines important Python concepts such as classes, objects, inheritance, JSON file handling, and custom exception handling into one practical project.

This project helped strengthen my understanding of OOP concepts and provided practical experience in developing a real-world application with data storage and error handling.