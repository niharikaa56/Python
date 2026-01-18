    # Create:
    # Class Person → name, age Class Student inherits Person → roll_no 
    #  Class CollegeStudent inherits Student → college_name
    # Display all details using object of CollegeStudent.

    # Create:
    # Class Company → company_name
    # Class Employee inherits Company → emp_id
    # Class Manager inherits Employee → department
    # Print all values using Manager object.
class Company:
        def company_name(self,name):
            self.name=name
class Employee(Company):
        def emp_id(self,id):
            self.id=id
class Manager(Employee):
        def department(self,dep_name):
            self.dep_name=dep_name
        def display(self):
              print("company name :",self.name)
              print("emp_id:",self.id)
              print("department name :",self.dep_name)

m=Manager()
m.company_name("LG")
m.emp_id(101)
m.department("HR")
m.display()
# Create:
# Class A → x = 10
# Class B inherits A → y = 20
# Class C inherits B → z = 30
# Print sum of x + y + z using object of C
class A:
      def __init__(self,x):
            self.x=x
class B(A):
      def __init__(self,x,y):
        super().__init__(x)
        self.y=y
      
class C(B):
      def __init__(self, x, y,z):
            super().__init__(x, y)
            self.z=z

      def sum(self):
            print(self.x+self.y+self.z)

c=C(10,20,30)
c.sum()

# Create : Class Person → name, age
# Class Student inherits Person → roll_no
# Class CollegeStudent inherits Student → college_name
# Display all details using object of CollegeStudent.
class Person:
      def __init__(self,name ,age):
            self.name=name
            self.age=age
class Student(Person):
      def __init__(self, name, age,roll_no):
            super().__init__(name, age)
            self.roll_no=roll_no
class CollegeStudent(Student):
      def __init__(self, name, age, roll_no,collegename):
            super().__init__(name, age, roll_no)
            self.collegename=collegename
      def display(self):
            print("name is",self.name)
            print("age is",self.age)
            print("roll_no is",self.roll_no)
            print("college name is",self.collegename)

c=CollegeStudent("niharika",21,22,"adypu")
c.display()
          
# Create:
# Class Account → account_no, balance
# Class SavingAccount inherits Account → interest_rate
# Class PremiumSaving inherits SavingAccount → bonus
# Print all values using object of PremiumSaving.
class Account:
      def __init__(self,account_no,balance):
            self.account_no=account_no
            self.balance=balance
class SavingsAccount(Account):
      def __init__(self, account_no, balance,interest_rat):
            super().__init__(account_no, balance)
            self.interest_rat=interest_rat
class PremiumSaving(SavingsAccount):
      def __init__(self, account_no, balance, interest_rat,bonus):
            super().__init__(account_no, balance, interest_rat)
            self.bonus=bonus

      def details(self):
            print(self.account_no)
            print(self.balance)
            print(self.interest_rat)
            print(self.bonus)


p=PremiumSaving(10111,12000,5,600)
p.details()