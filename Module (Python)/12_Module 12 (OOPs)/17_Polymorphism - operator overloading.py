class Rectangle():

    def __init__(self, length, breadth):
        # Runs when an object is created; stores length and breadth
        self.length = length
        self.breadth = breadth

    def area(self):
        # Normal method: returns length times breadth
        return self.length * self.breadth

    # Operator overloading: this defines what "+" means for two Rectangle objects
    def __add__(self, other):
        # r1 + r2 calls this; self is r1, other is r2, and we add their areas
        return self.area() + other.area()

r1 = Rectangle(5, 5)
r2 = Rectangle(6, 6)
print(r1.area())  # 25
print(r2.area())  # 36
print(r1 + r2)    # Python calls r1.__add__(r2), so this prints 25 + 36 = 61