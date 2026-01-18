class Employee:
    company="Apple"
    def show(self):
        print(f"The name is {self.name} and company is {self.company}")

    @classmethod
    def changecompany(cls,newComapany):
        cls.company=newComapany

e1=Employee()
e1.name="niha"
e1.show()
e1.changecompany("tesla")
e1.show()
print(Employee.company)
      
