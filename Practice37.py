class Parent:
    def show(self):
        print("i am parent class")

class Child(Parent):
    def details(self):
        print("i am child class")

c=Child()
c.show()
c.details()

# Create a class Person with method talk().
# Create a class Student that inherits Person and adds method study().
# Create object of Student and call both methods

class Parent:
    def talk(self):
        print("Parent talks")
class Student(Parent):
    def study(self):
        print("student study")
s=Student()
s.talk()
s.study()

# Write a program where:
# Class Animal has method sound()
# Class Cat inherits Animal and has method meow()
# Call both methods using Cat object

class Animal:
    def sound(self):
        print("All animals make some sound")
class Cat(Animal):
    def meow(self):
        print("cat makes sound meoww")

c=Cat()
c.sound()
c.meow()

# Create class A with variable x = 10.
# Create class B that inherits A and adds variable y = 20.
# Print sum using object of B.

class A:
    def __init__(self,x=10):
        self.x=x
class B(A):
    def add(self,y=20):
        self.y=y
        print(self.x+y)
b=B()
b.add()

# Class Grandparent → method house()
# Class Parent inherits Grandparent → method car()
# Class Child inherits Parent → method bike()
# Call all methods using Child object.

class GrandParent:
    def house(self):
        print("we all love in our grandparent house")
class Parent(GrandParent):
    def Car(self):
        print("we have a car for our family")
class Child(Parent):
    def bike(self):
        print("Our child has a bike too")

c=Child()
c.house()
c.Car()
c.bike()

#Create base class Shape with method draw(). 
# Create classes Circle and Square that inherit Shape.
# Each child class has its own method.
# Call methods using both objects.
class Shape:
    def draw(self):
        print("you can draw any shape you want")
class Circle(Shape):
    def circle2(self):
        print("you can draw circle too")
class square(Shape):
    def square2(self):
        print("you can draw square too")

c=Circle()
s=square()
c.draw()
c.circle2()
s.draw()
s.square2()