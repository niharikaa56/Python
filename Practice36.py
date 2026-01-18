# 1. Student Record : Create a class Student with:name, roll, marks constructor method to display details
class Student:
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
    def display(self):
        print(f"Our student name is {self.name} roll no is {self.roll}and marks is {self.marks}")
s=Student("niha",10,60)
s.display()

class BankAccount:
    def __init__(self, account_no, name, balance):
        self.account_no = account_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Amount Deposited: {amount}")
        print(f"Current Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance = self.balance - amount
            print(f"Amount Withdrawn: {amount}")
            print(f"Current Balance: {self.balance}")

    def show_balance(self):
        print("Final Balance Details:")
        print(f"Account No: {self.account_no}")
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")


# Using the class
b = BankAccount(202020, "Niha", 20000)
b.deposit(2000)     # 22000
b.withdraw(5000)    # 17000
b.show_balance()
