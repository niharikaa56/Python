# 6.	Write a program to check whether a number is even or odd.
a=int(input("enter first number"))
print("Even") if a%2==0 else print("odd")

# 7.	Write a program to check whether a number is positive, negative or zero.
print("positive") if a>0 else print("zero") if a==0 else print("negative")

# 8.	Write a program to find the largest of two numbers.

b=int(input("enter sec number"))
print("first number is largest") if a>b else print("Second number is largest")

# 9.	Write a program to find the largest of three numbers.
a=int(input("enter first number"))
b=int(input("enter second number"))
c=int(input("enter third number"))
if(a>b and a>c):
    print("first number is largest")
elif(b>a and b>c):
    print("second number is largest")
else:
    print("third number is largest")

# 10.	Write a program to check whether a year is a leap year.
year=int(input("enter a year"))
if(year%4==0 and year%100!=0 or year%400==0):
    print("leap year")
else:
    print("not a leap year")