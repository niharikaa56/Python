class Student:
    def set_Name(self,name):
        self.name=name
    def get_Name(self):
        print("The name is",self.name)

e1=Student()


e1.set_Name("niharika")
e1.get_Name()

class Mobile:
    def set_name(self,brand,price):
        self.brand=brand
        self.price=price
    def get_name(self):
        print(f"Phone ki brand hai {self.brand} aur price hai {self.price}")

m=Mobile()
m.set_name("Redmi-5G",28000)
m.get_name()