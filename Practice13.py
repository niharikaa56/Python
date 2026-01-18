# Create a class Student with a method to print a message.

class Student:
    def display(self):
        print("hello how r you ?")
s=Student()
s.display()

# Create a class Employee and create 3 objects of it
class Employee:
    def emp(self,name,age,id):
        self.name=name
        self.age=age
        self.id=id

E=Employee()
E.emp("niharika",21,101)
print(E.name)
print(E.age)
print(E.id)

# Write a program to show that multiple objects can access same method.
class Demo:
    def show():
        print("hi i am usinng same method")
a=Demo
b=Demo
a.show()
b.show()


# Create a class Car and display its object type.
class Car:
    def parts():
        pass
c=Car()
print(type(c))

# Write a program to create object dynamically using input.
class Object:
    def details(self,name,age):
        self.name=name
        self.age=age

name=input("enter your name")
age=input("enter your age")
obj=Object()
obj.details(name,age)
print(obj.name)
print(obj.age)