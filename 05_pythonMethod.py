from constructor import Mobile


class Student:
    college_name = "JIBC"

    @classmethod
    def displayMethod(cls):
        print(cls.college_name)

    @classmethod
    def display_car(cls,name):
        print(cls.college_name,name)
        print(cls.college_name)
Student.displayMethod()
Student.display_car('dipesh')

class Mobile:
    @staticmethod
    def is_expensivePrice(price):
        if price>100:
            return "yes, expensive"
        else:
            return "no, cheaper"
print(Mobile.is_expensivePrice(500))

class Pen:
    def __init__(self):
        self.model = 'RealMe x'

        # Instance Method without external parameter
    def show_model(self):
        print("Model:", self.model)  # Accessing instance variable using self

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def show_model(self):
        print(self.make, self.model, self.year)

class Toyota(Car):
    def print_model(self):
        print(self.make, self.model, self.year)

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def vehicle_model(self):
        print(self.make, self.model, self.year)

class Car(Vehicle):
    def car_model(self):
        print(self.make, self.model, self.year)

# 1. Create a Toyota object (it uses the Parent's __init__ automatically)
my_toyota = Car('Toyota', 'Camry', 2025)

# 2. Call its own method
my_toyota.car_model()
# Output: Toyota Camry 2025

# 3. It can also call the inherited method!
my_toyota.vehicle_model()
# Output: Toyota Camry 2025


