# Namespace = A place in memory where variables are stored.
# namespace is like the storage area for the variables.
# types of namespaces
# 1. class namespace
# 2. instance namespace

class Mobile:
    fp="yes"

realme=Mobile()
redmi=Mobile()
iphone=Mobile()
realme.fp="not working" # instance namspace

print(iphone.fp)
print(realme.fp)
print(iphone.fp)

# instance namespaces

#methods in python
# types of method in python
# 1. instance method = works with object data
# 2. class method= works with class data
# 3. static method =helper function

#1 instance method
# this was worked with the instance variables
# we use self
# Example
class Student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Student Name",self.name)

s1=Student("Hieu")
s1.display()

# class method
# @classmethod
# cls =class
class College:
    college_name="JIBC"

    @classmethod
    def show_college(cls):
        print("College Name",cls.college_name)
College.show_college()


# static method
class Calculator:
    @staticmethod
    def add(a,b):
        print(a+b)
Calculator.add(1,2)

# inheritance
# Inheritance means one class can use the properties and methods of another class.
# Inheritance helps:
# reuse code
# reduce duplication
# organize programs better

class Animal:
    def sound(self):
        print("Animals make sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()

d.sound()






