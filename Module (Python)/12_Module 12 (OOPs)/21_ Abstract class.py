# Imports the abstract class from the other file
from my_abstract_class import Shape


# Child class: inherits from Shape, so it must define area
class Circle(Shape):

    # Stores the radius when the object is created
    def __init__(self, radius):
        self.radius = radius

    # Circle's own area: 3.14 * radius * radius
    def area(self):
        return 3.14 * self.radius * self.radius


# Child class: inherits from Shape, so it must define area
class Rectangle(Shape):

    # Stores length and breadth when the object is created
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    # Rectangle's own area: length * breadth
    def area(self):
        return self.length * self.breadth


# Child class: inherits from Shape, so it must define area
class Square(Shape):

    # Stores the side when the object is created
    def __init__(self, side):
        self.side = side

    # Square's own area: side * side
    def area(self):
        return self.side * self.side


# Same method name, different result for each shape (polymorphism)
c1 = Circle(5)
print(c1.area())  # 78.5

r1 = Rectangle(2, 4)
print(r1.area())  # 8

s1 = Square(2)
print(s1.area())  # 4
