# Write a program to show difference between instance and class variable.
# Create a class variable and access it using object.

# Change class variable value and show effect on all objects.
class Animal:
    kingdom="animalia"
    def __init__(self,cat,dog):
        self.cat=cat
        self.dog=dog
    def details(self):
        print(f"One of my pet is {self.dog}and other is{self.cat} ")

animal=Animal("tomm","biilu")
print(animal.kingdom)
# Animal.kingdom="Cockroach"
animal.details()

# Count number of objects created using class variable.

class count:
   total=0
   def __init__(self):
      count.total +=1

c1=count()
c2=count()
print(count.total)