# dir
x = [1 , 2, 3]
print(dir(x))
print(x.__add__)

# dict
class Person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age
        self.version = 1

p=Person("Alice",30)
print(p.__dict__)  #we get attributes as a dictoionary

# help
print(help(Person))