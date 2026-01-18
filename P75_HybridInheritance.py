# Create a class Vehicle with method start().
# Create classes Car and Bike that inherit Vehicle.
# Each child class has its own method.
class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Car(Vehicle):
    def run(self):
        print("car is starting")
class Bike(Vehicle):
    def running(self):
        print("Bike is starting")
b=Bike()
b.start()
b.running()

c=Car()
c.start()
c.run()
# Create a base class Shape with method draw().
# Create Circle and Square classes that inherit Shape.
class Shape:
    def draw(self):
        print("you can draw with any shape")
class Circle(Shape):
    def circle_Draw(self):
     print("you can draw a shape called as circle")
class square(Shape):
    def square_Draw(self):
     print("you can draw a shape called as square")

s=square()
s.draw()
s.square_Draw()

sh=Circle()
sh.draw()
sh.circle_Draw()

# Create class A with method showA().
# Create class B inherits A with method showB().
# Create class C inherits A with method showC().
# Create class D inherits B and C with method showD().
class A:
    def show(self):
        print("Class A")
class B(A):
    def showB(self):
        print("Class B")
class B(A):
    def showB(self):
        print("Class B")

# Create class Person with method details().
# Create class Student(Person).
# Create class Employee(Person).
# Create class Intern(Student, Employee).

# Create class Device.
# Create Mobile(Device) and Laptop(Device).
# Create SmartDevice(Mobile, Laptop).

