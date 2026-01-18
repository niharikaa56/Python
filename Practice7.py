# 1.	Write a Python program to print “Hello World”.

print("Hello World!!!!!!")

# 2.	Write a program to take name and age from the user and display them

name=input("enter your name")
age=int(input("enter your age"))
print(f"your name is {name} and age is {age}")

# 3.	Write a program to add two numbers entered by the user.

a=int(input("enter first number"))
b=int(input("enter Second number"))
sum=a+b
print("addition of rtwo number is",sum)

# 4.	Write a program to calculate simple interest.

principle=float(input("Enter principle amount"))
rate=float(input("Enter rate of interest "))
years=float(input("Enter years "))
si=(principle*rate*years)/100
print(f"The simpe interest for principle{principle} rate{rate}and years{years} is",si)

# 5.	Write a program to calculate the area of a circle
from math import pi
radius=float(input("enter radius"))
area=pi*radius
print("The area of circle is",area)