class Student:
    name="niharika"
    age=21
    city="pune"

s=Student()
print(s.name)
print(s.age)

# Create a class Book with attributes title and price. Create an object and print its details.
class Book:
    tittle="Love of heavens"
    price=550

b=Book()
print(b.tittle)
print(b.price)
# Q2. Write a class Student with method setData(name, marks) and showData().
class Student:
    def setData(self):
        self.name="arya"
        self.marks=89
s1=Student()
s1.setData()
print(s1.name)
print(s1.marks)
# Q3. Create a class Mobile with brand and price using constructor.
class Mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
m=Mobile("redmi",12000)
print(m.brand)
print(m.price)

# Q4. Write a program to create two objects of the same class and show different values.
class Mommy:
    def __init__(self,gussa,taana):
        self.gussa=gussa
        self.taana=taana
mum=Mommy("kaam dhandha hai nhi","shutuppp")
print(mum.gussa)
print(mum.taana)
# Q5. Create a class Animal with a method speak() that prints "Animal speaks".
class Animal:
    def speak(self):
        print("Animal speaks")
A=Animal()
A.speak()
# Q6. Create a class Employee with id and salary and display details.
class Employee:
    def details(self):
        self.id = 101
        self.salary = 12300

emp = Employee()
emp.details()
print(emp.id)
print(emp.salary)


# Q7. Create a class Rectangle with length and breadth and find area.
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
r=Rectangle(5,5)
print(r.area())
# Q8. Create a class Bank with account holder name and balance, and a method to show details.
class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def details(self):
        print(f"this account holder name is {self.name} and balance is{self.balance}")

bank=Bank("niha",120000)
bank.details()