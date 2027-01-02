# OOP Concepts

# Class

class Student:
    name="Vishwa"
    age=19

s1=Student()
s1=Student()

print(s1.name)
print(s1.age)

# __init__
# METHOD 1
class Abc:
    def __init__(self,name,age):
        self.name=name
        self.age=age
name1=input("Enter name for obj1:")
age1=input("Enter age for obj1:")
s1=Abc(name1,age1)

name2=input("Enter name for obj2:")
age2=input("Enter age for obj2:")
s2=Abc(name2,age2)

print(s1.name, "-", s1.age)
print(s2.name, "-", s2.age)

#METHOD 2

class XYZ:
    def __init__(self):
        self.name=input("Enter Your name:")
        self.subject=input("Enter Your Favourite Subject:")

s1=XYZ()
s2=XYZ()

print(s1.name, "=",s1.subject)
print(s2.name, "=",s2.subject)