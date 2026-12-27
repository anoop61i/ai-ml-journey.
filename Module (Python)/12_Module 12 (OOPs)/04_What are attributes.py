class Students:
    pass

s1 = Students()
s2 = Students()

# these are the attribute of the obj s1
s1.name = "John" # attribute should be created before hand inside the class
s1.age = 23

print(s1.name)
print(s1.age)

# Dunder which give obj attribute in a dictinory 
print(s1.__dict__)