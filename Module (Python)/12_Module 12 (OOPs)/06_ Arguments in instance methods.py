# instance method 
# defined inside a class which is bounded to/ associated with the instance/ obj.

class Students:
    """
    this class manage the students info
    """
    def study(self, hrs): # this is instance method, where hrs is the argument 
        print(f"The students has studied {hrs}hrs")

    def sports(self,sport): # here sport is the argument in the instance method
        print(f"Student play the {sport}")

s1 = Students()
s1.study(3)
s1.sports("Football")

print("----------------------------")
s2 = Students()
s2.study(2)
s2.sports("Volleyball")

"""
when we call an instance METHOD using obj/instance  of the class, python
passes the obj itself as the 1st  argument to the method
that 1st argument is standard by self 
"""

