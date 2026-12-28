# __init__ is the constructor (initializer). It runs automatically when an object is created.
# It sets the starting values of the object, like self.name = name.

class Students:
    """
    this class manage the students info
    """
    def __init__(self, name, marks): # 
            print("It's automatically called when obj is created") 
            self.name = name #s1.name = Ankit
            self.marks = marks #s1.marks = 85 

    def study(self, hrs): # this is instance method, where hrs is the argument 
        print(f"The students has studied {hrs}hrs")

    def sports(self,sport): # here sport is the argument in the instance method
        print(f"Student play the {sport}")

s1 = Students("Ankit", 85) # assiging values

# obj.attribute_name = value
s1.grade = "A"

print(s1.name, s1.marks,s1.grade)

s1.study(3)
s1.sports("Volleyball")

print(s1.__dict__)