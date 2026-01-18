# # Level 1 – Basic

# Create a class Car with attributes brand and color. Create an object and print its details.
class Car:
    brand="hyundai"
    color="black"
c=Car()
print(c.brand)
print(c.color)
# Create a class Student with attributes name and marks. Initialize them using __init__ and print them.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
s=Student("niha",90)
print(s.name)
print(s.marks)

# Create a class Book with attributes title and author. Add a method showBook() to print the details.
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def showBook(self):
        print(f"The book name is{self.title} and author is{self.author}")
b=Book("powerless","alice")
b.showBook()

# Level 2 – Methods

# Create a class Circle with attribute radius. Add a method area() to calculate and return the area.
class Circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius
c=Circle(2)
print(c.area())


# Create a class Employee with attributes name and salary. Add a method showDetails() to print the details.
class Employye:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def showdetails(self):
        print(f"the name of employee is{self.name} and salary is{self.salary}")

emp=Employye("aryan",20000)
emp.showdetails()
# Create a class Mobile with attributes brand and price. Add a method discount() that reduces price by 10% and prints the new price.
# Create a class Mobile with attributes brand and price. 
# Add a method discount() that reduces price by 10% and prints the new price.

class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def discount(self):
        reduce_price = self.price * 0.10   # 10% discount
        new_price = self.price - reduce_price
        print(f"Brand: {self.brand}")
        print(f"Original Price: {self.price}")
        print(f"Price after 10% discount: {new_price}")

mob = Mobile("Redmi", 12000)
mob.discount()
