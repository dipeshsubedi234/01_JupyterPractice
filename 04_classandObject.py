# how to create the class
class Mobile:
    def __init__(self):
        self.model = 'iPhone'
    def show_model(self):
        print('Model:', self.model)
# 1. Create an object of the Mobile class
my_phone = Mobile()
readme=Mobile()
realme=Mobile()

# 2. Call the show_model method
my_phone.show_model()
readme.show_model()
realme.show_model()

# creating the constructor
# constructor is defined whenever object is called.
# constructor are two types:
#      a. constructor without parameters
#      b. constructor with parameters
# class Mobile:
#     def __init__(self):
#         self.model = 'RealMe x'
# realme = Mobile()

# constructor with parameter
class Mobile:
    def __init__(self,m):
        self.model = m
realme=Mobile('RealMe x')
print(realme.model)

# Creating the BankAccount class
class BankAccount:

    # Constructor
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    # Deposit method
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("$", amount, "deposited successfully.")

    # Show balance method
    def show_balance(self):
        print("Account Holder :", self.account_holder)
        print("Current Balance: $", self.balance)


# Creating account object
account1 = BankAccount("Alice", 100)

# Depositing money
account1.deposit(50)

# Showing updated balance
account1.show_balance()


# variables
# variable is to store the data
# there are two types of variables
# a. instance variable
# b. class variable/ static variable

# class variable
class Student:
    college='JIBC'

    def __init__(self,name):
        self.name = name

s1=Student('yen san') #instance variable example
s2=Student('duc san')

print(s1.college) # class variable example
print(s2.college)


class Car:
    # Class Variable
    showroom_name = "Apex Motors"

    # Constructor
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    # Method
    def display_car_details(self):
        print("Showroom Name:", Car.showroom_name)
        print("Car Brand:", self.brand)
        print("Car Price: $", self.price)
        print("----------------------")


# Object 1
car1 = Car("Tesla", 50000)

# Object 2
car2 = Car("BMW", 60000)

# Calling Methods
car1.display_car_details()
car2.display_car_details()