class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_model (self):
        print(self.name)
        print(self.age)
person=Person('Ram', 20)
person.show_model()
print(person.name)
print(person.age)

class Student:
    def __init__(self, roll, name, age):
        self.roll = roll
        self.name = name
        self.age = age
    def show_model (self):
        print(self.name, self.roll, self.age)
student = Student(3, 'dipped', 40)
student.show_model()

class Mobile:
    def __init__(self):
        self.model='Iphone'
    def show_model (self):
        print('Model:', self.model)
iphone = Mobile()
iphone.show_model()

# constructor
class Mobile:
    def __init__(self):
        self.model ='Iphone2'
iphone = Mobile()