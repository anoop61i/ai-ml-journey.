class Students:
    """
    this class manage the students info
    """
    clg = "Gateway education"
    deprt = "Computer Science"

    def __init__(self, name, marks):
        self.name = name  # s1.name = Ankit
        self.marks = marks  # s1.marks = 85

    def study(self, hrs):  # this is instance method, where hrs is the argument
        print(f"The students has studied {hrs}hrs")

    def sports(self, sport):  # here sport is the argument in the instance method
        print(f"Student play the {sport}")

    @staticmethod
    def greeting():  # class method: cls refers to the whole class, not one object
        print("Welcome to our college")

    @classmethod
    def change_dept(cls, new_dept):  # class method that changes a shared class variable
        cls.deprt = new_dept


s1 = Students("Ankit", 85 )
s1.greeting()
print(s1.__dict__)
s1.study(3)
s1.sports("e-sports")
s1.change_dept("Data Science")
print(f"Deparment of Student1 is changeds to {s1.deprt}")
