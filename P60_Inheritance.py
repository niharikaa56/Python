class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def show(self):
        print(f"the name of the empolye: {self.id} is {self.name}")

class Programmer(Employee):
    def showlaunguage(self):
        print("the default laungauge si python")

e=Employee("niharika",30)
e.show()
# e.showlaunguage() this will not run
e1=Programmer("adhya",20)
e1.show()
e1.showlaunguage()
