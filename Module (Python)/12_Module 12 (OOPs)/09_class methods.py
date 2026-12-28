"""
Class methods work on the class itself, not on one object, and use cls instead of self.
They are used for data shared by all objects, and are marked with @classmethod.
"""

class Students:
    """
    this class manage the students info
    """
    clg = "Gateway education"
    deprt = "Computer Science"
    count = 0  # class variable: counts how many students are created

    def __init__(self, name, marks):
        self.name = name  # s1.name = Ankit
        self.marks = marks  # s1.marks = 85
        Students.count += 1  # every new student increases the shared count

    def study(self, hrs):  # this is instance method, where hrs is the argument
        print(f"The students has studied {hrs}hrs")

    def sports(self, sport):  # here sport is the argument in the instance method
        print(f"Student play the {sport}")

    @classmethod
    def total_students(cls):  # class method: cls refers to the whole class, not one object
        print(f"Total students in {cls.clg}: {cls.count}")

    @classmethod
    def change_dept(cls, new_dept):  # class method that changes a shared class variable
        cls.deprt = new_dept


s1 = Students("Ankit", 85)
print(s1.clg, "\n", Students.deprt)
print(s1.__dict__)
s1.study(3)
s1.sports("Volleyball")
print("-----------------------------")


s2 = Students("Anoop", 95)
print(s2.clg, "\n", Students.deprt)  # we can use either obj name or class name to call class variable
print(s2.__dict__)
s2.study(6)
s2.sports("e-sports")
print("-----------------------------")

Students.total_students()  # Total students in Gateway education: 2
Students.change_dept("Data Science")  # changes department for every student
print(f"Deparment of Student1 and Student2 is changeds to {s1.deprt, s2.deprt}")  # Data Science Data Science