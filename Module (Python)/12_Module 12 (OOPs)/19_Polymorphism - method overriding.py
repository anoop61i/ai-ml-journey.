# Parent class
class Employee():

    # Parent version of the method, returns 45
    def working_hours(self):
        return 45

# Child class, inherits from Employee
class Intern(Employee):

    # Method overriding: same name as the parent's method, but new behaviour
    def working_hours(self):
        return 40

e1 = Intern()

# Python uses the child's version, so this prints 40
print(e1.working_hours())