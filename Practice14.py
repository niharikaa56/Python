# Write a class Student with constructor to initialize name and age.

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
s=Student("niha",21)
print(s.name)
print(s.age)


# Create a class Employee with constructor and display data.

class Employee:
    def __init__(self,name,id,department):
        self.name=name
        self.id=id
        self.department=department

emp=Employee("riya",201,"HR")
print(emp.name,emp.id,emp.department)

# Write a program to show constructor is called automatically.
class Demo:
    def __init__(self):
        print("hey")

D=Demo()

# Create a class with default constructor.
class Time:
    def __init__(self):
        pass
Time()
# Write a program with parameterized constructor.
class add:
    def __init__(self,a,b):
        print(a+b)

a=add(5,6)