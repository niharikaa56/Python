#1. Take name, age, and city from the user and print:


#My name is Amit, I am 20 years old and I live in Delhi.

name=input("enter your name")
age=int(input("enter your age"))
city=input("enter your city")

print(f"My name is{name} and i am {age} years old and i live in {city}")

#2. Using f-string, print the square and cube of a number.
n=int(input("enter a number"))
square=n*n
cube=n*n*n
print(f"the square of entered number is {square} and cube is {cube}")