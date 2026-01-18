class bird:
    def fly(self):
        print("Birds can fly")
class Sparrow(bird):
    def fly(self):
        print("Sparow fly so low")

b=  bird()
s=Sparrow()
b.fly()
s.fly()

class Employee:
    def salary(self):
        print("Base salary is 10000")
class Manager(Employee):
    def salary(self):
        print("Manager salary is 20000")

e=  Employee()
m=Manager()
e.salary()
m.salary()

# 1. Banking System (Very Common in Exams)# Create:
# Class Bank → method get_interest() → "Interest rate is 4%"
# Class HDFC → override → "Interest rate is 6%"

class Bank:
    def get_interest(self):
        print("Interest rate is 4%")
class HDFC(Bank):
    def get_interest(self):
       print("Interest rate is 6%")
b=Bank()
h=HDFC()
b.get_interest()
h.get_interest()

# 2. Payment System (Real-world + Interview Favorite)
# Create:
# Class Payment → method pay() → "Processing payment"
# Class UPI → override → "Payment done using UPI"

class Payment:
    def pay(self):
        print("Processing payment")
class Upi(Payment):
    def pay(self):
       print("Payment done using UPI")
p=Payment()
u=Upi()
p.pay()
u.pay()

# 3. Employee Bonus (Using super – Important Concept)
# Create:
# Class Employee → method bonus() → "Employee bonus: 5000"
# Class Developer → override:
# Call parent method using super()
# Print "Developer bonus: 10000"
class Employee:
    def bonus(self):
        print("Employee bonus is : 5000")
class Developer(Employee):
    def bonus(self):
        super().bonus()
        print("Developer bonus: 10000")

d=Developer()
d.bonus()



