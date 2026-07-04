print("\nQ1")
class BankAccount:
    def __init__(self, account_number, owner_name,balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
    
    def deposit(self,amount):
        if(amount>0):
            self.balance = amount+self.balance
            print("Amount deposited successfully!")
        else:
            print("Invalid amount")

    def withdraw(self,amount):
        if(self.balance < amount):
            print("Insufficient balance.")
        elif amount <= 0:
            print("Invalid withdrawal amount.")
        else:
            self.balance -= amount
            print("Amount debited successfully!")
    
    def check_balance(self):
        print("Available balance :",self.balance)

acc1 = BankAccount(1234,"Ritesh",5000)
acc1.deposit(4000)
acc1.withdraw(20)
acc1.check_balance()

print("\nQ2")
'''
In Python, mutable objects like lists, dictionaries, or sets should not be used as default arguments in functions or constructors because they are passed by reference. If multiple objects share the same mutable default, changes in one object will reflect in all others. The safe approach is to use None as the default and create a new mutable object inside the constructor
'''
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.review_list = []
        # OR
        # self.review_list = review_list if review_list is not None else []
    
    def add_new_review(self, review):
        self.review_list.append(review)
        print("review added successfully")
    
    def count_reviews(self):
        print("Total reviews :",len(self.review_list))
    
    def display_reviews(self):
        if not self.review_list:
            print("reviews not yet.")
        else:
            print(f"Reviews for '{self.title}':")
            for i, review in enumerate(self.review_list, start=1):
                print(f"{i}. {review}")

b = Book("Python Basics", "John Doe")

b.add_new_review("Excellent book!")
b.add_new_review("Very helpful.")

b.count_reviews()
b.display_reviews()

print("\nQ3")
class Student:
    def __init__(self, name, roll_no, marks):
        self.__name = name
        self.set_roll_number(roll_no)
        self.set_marks(marks)
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
        if(marks>=0):
            self.__marks = marks
        else:
            raise ValueError("Marks cannot be negative")

    def get_roll_number(self):
        return self.__roll_no
    
    def set_roll_number(self, roll_number):
        if(roll_number >0 and roll_number <=100):
            self.__roll_no = roll_number
        else:
            raise ValueError("Roll number must be between 1 and 100")
    
    def display(self):
        print(f"Name: {self.__name}, Roll No: {self.__roll_no}, Marks: {self.__marks}")

s1 = Student("Ritesh",34,98)
s1.display()

print("\nQ4")
from abc import ABC
class Shape(ABC):
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    
    def area(self):
        print("The area of circle is :",(3.142*self.radius*self.radius))

class Rectangle(Shape):
    def __init__(self, width, length):
        self.width = width
        self.length = length
    
    def area(self):
        print("The area of the rectangle is :",(self.length*self.width))
    
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self. height = height
    
    def area(self):
        print("The area of triangle is :",(0.5*self.base*self.height))

r = Rectangle(5, 10)
c = Circle(3)
t = Triangle(5,6)

r.area()
c.area()
t.area()

print("\nQ5")

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

class Car(Vehicle):
    def __init__(self,brand,model,seats):
        super().__init__(brand,model)
        self.seats = seats
    
    def display_info(self):
        super().display_info()
        print(f"seats : {self.seats}")

class Bike(Vehicle):
    def __init__(self, brand, model,engine_cc):
        super().__init__(brand,model)
        self.engine_cc = engine_cc

    def display_info(self):
        super().display_info()
        print(f"engine cc: {self.engine_cc}")

car1 = Car("Toyota", "Corolla", 5)
bike1 = Bike("Yamaha", "R15", 155)
car1.display_info()
bike1.display_info()

print("\nQ6")

class Employee(ABC):
    def calculate_salary():
        pass

class Intern(Employee):
    def __init__(self, stipend):
        self.stipend =stipend
    
    def calculate_salary(self):
        print("The stipend of intern is :",self.stipend)

intern = Intern(15_000)
intern.calculate_salary()

print("\nQ7")
class Person:
    def __init__(self,name, age=None, address=None):
        self.name = name
        self.age = age
        self.address = address
    
    def display(self):
        print("name :",{self.name})
        if(self.age is not None):
            print("age :",self.age)
        if(self.address is not None):
            print("address :",self.address)

p1 = Person("Alice")
p1.display()

p2 = Person("Bob", 25)
p2.display()

p3 = Person("Charlie", 30, "123 Street")
p3.display()

print("\nQ8")

class Player:
    player_count = 0
    def __init__(self,name, level):
        Player.player_count += 1
        self.name = name
        self.level = level
    
    def display(self):
        print(f"Name: {self.name}, Level: {self.level}")

    @classmethod
    def total_players(cls):
        print(f"Total players created: {cls.player_count}")
    
p1 = Player("Ritesh",3)
p2 = Player("Rahul",1)
p1.display()
p2.display()
Player.total_players()

print("\nQ9")
class Herbivores:
    def eat_plants(self):
        print("Eat plats")

class Carnivores:
    def eat_meats(self):
        print("Eat meats")

class Omnivores:
    def eats_both(self):
        print("Eat both meat and plant")

class Bear(Herbivores,Carnivores, Omnivores):
    def __init__(self, name):
        self.name = name
    
    def show_diet(self):
        print(f"{self.name} can eat :")
        self.eat_plants()
        self.eat_meats()
        self.eats_both()

b1 =Bear("bear")
b1.show_diet()

print("\nQ10")

