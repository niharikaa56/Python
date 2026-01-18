# Class : A Class is like an object constructor, or a "blueprint" for creating objects.

class Person:
    name="niharika"
    occupation="student"
    course="Bca"
    def info(self):
       print(f"{self.name} is a {self.occupation}")
a=Person()
a.name="shubham"
a.occupation="accountant"
# print(a.name)
# print(a.occupation)
a.info()

class Employee():
    name="Alice"
    emp_id=2
    Job="It Manager"
a=Employee()
print(a.name)
print(a.emp_id)
print(a.Job)
