"""
Class variables are variable which are defind inside a class
class varibale are same for the every obj 
"""

class Students:
    """
    this class manage the students info
    """
    clg = "Gateway education"
    deprt = "Computer Science"

    def __init__(self, name, marks): 
            self.name = name #s1.name = Ankit
            self.marks = marks #s1.marks = 85 

    def study(self, hrs): # this is instance method, where hrs is the argument 
        print(f"The students has studied {hrs}hrs")

    def sports(self,sport): # here sport is the argument in the instance method
        print(f"Student play the {sport}")


s1 = Students("Ankit", 85)
print(s1.clg,"\n",Students.deprt)
print(s1.__dict__)
s1.study(3)
s1.sports("Volleyball")
print("-----------------------------")


s2 = Students("Anoop", 95)
print(s2.clg,"\n",Students.deprt) # we can use either obj name or class name to call instance variable
print(s2.__dict__)
s2.study(6)
s2.sports("e-sports")

