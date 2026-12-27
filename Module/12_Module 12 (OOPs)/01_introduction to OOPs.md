# Introduction to Object-Oriented Programming in Python

## What is OOP?

Object-Oriented Programming (OOP) is a way of writing code where we organize our program around **objects** instead of just functions and logic. An object bundles data (called **attributes**) and the actions that work on that data (called **methods**) into one place.

## Why use OOP?

1. **Organized code:** related data and functions live together.
2. **Reusability:** write a class once, create many objects from it.
3. **Easier to maintain:** change one class without breaking everything else.
4. **Models the real world:** a Car, a Student, or a BankAccount can all be classes.

## Key terms

- **Class:** a blueprint for creating objects.
- **Object:** an instance of a class, created from the blueprint.
- **Attribute:** a variable that belongs to an object.
- **Method:** a function that belongs to a class.
- **self:** refers to the current object inside a method.
- **\_\_init\_\_:** a special method that runs automatically when an object is created.

## The four pillars of OOP

1. **Encapsulation:** keeping data and methods together, and controlling access to them.
2. **Abstraction:** hiding complex details and showing only what is necessary.
3. **Inheritance:** a new class can reuse the features of an existing class.
4. **Polymorphism:** the same method name can behave differently in different classes.

## Example: a simple class

```python
class Car:
    # The __init__ method sets up the object when it is created
    def __init__(self, brand, color):
        self.brand = brand    # attribute
        self.color = color    # attribute

    # A method: an action the object can perform
    def start(self):
        print(f"The {self.color} {self.brand} has started.")


# Creating objects from the class
car1 = Car("Toyota", "red")
car2 = Car("Honda", "blue")

# Using attributes and methods
print(car1.brand)   # Toyota
print(car2.color)   # blue

car1.start()        # The red Toyota has started.
car2.start()        # The blue Honda has started.
```

## Summary

A class is the blueprint, and objects are the real things 
built from it. In the next topics, we will learn about the four
pillars of OOP in detail.