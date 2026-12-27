# instance method 
# defined inside a class which is bounded to/ associated with the instance/ obj.

class Students:
    """
    this class manage the students info
    """
    def study(self): # this is the instance method 
        print(f"self is: {self}")
        print("The students has studied 3hrs")

s1 = Students()
print(f"obj is: {s1}")

s1.study()

"""
when we call an instance METHOD using obj/instance  of the class, python
passes the obj itself as the 1st  argument to the method
that 1st argument is standard by self 
"""

