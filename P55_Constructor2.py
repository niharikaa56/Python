class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p1=Person("Emily",21)
p2=Person("Niharika",21)
print(p1.name,p1.age)
print(p2.name,p2.age)

# It does not have to be named self, you can call it whatever you like, but it has to be the first parameter of any method in the class
class Person:
    def __init__(myobj,name,age=12):
        myobj.name=name
        myobj.age=age
p1=Person("Emily") # defalut age will be set 12
p2=Person("Niharika",21)
print(p1.name,p1.age)
print(p2.name,p2.age)
