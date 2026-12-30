class A:

    # First add: takes two numbers
    def add(self, num1, num2):
        return num1 + num2

    # Method overloading attempt: same name, three numbers
    # In Python this replaces the first add, so only this one exists
    def add(self, num1, num2, num3):
        return num1 + num2 + num3

obj = A()

# Calls the three-number add, so this prints 6
print(obj.add(1,2,3))