class Person:
    def __init__(self,n,o):
         print("hey i am a person")
         self.name= n
         self.occ= o
    def info(self):
        print(f"{self.name} is a {self.occ}")
    
a=Person("Niharika","Student")
b=Person("Divya","HR")
c=Person(1,2)
a.info()
b.info()
# print(a.name)
# a.name="divya"
# a.occ="HR"
# a.info()
