class Employee:
    companyname="Apple"
    def __init__(self,name):
        self.name=name
        self.raise_amt=0.02
    def showDetails(self):
        print(f"the name of the employee is {self.name} and the raise amount is {self.raise_amt} and in company {self.companyname}")

emp1=Employee("niharika")
emp1.raise_amt=0.3
emp1.companyname="AppleIndia"
Employee.companyname="gOOGLE"
emp1.showDetails()
emp2=Employee("Rohan")
emp2.companyname="nestle"
emp2.showDetails()


# Employee.showDetails(emp1)
