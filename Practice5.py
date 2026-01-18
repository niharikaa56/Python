# Basic Syntax
print("Hello,World!")
print("""My name is Niharika
      i am 21 years old
      and currently studying BCA""")
print('niharika is good at learning "python"')

# Variables and data types
a=5
b=5.6
c="niharika"
d=7j
print(type(a))
print(type(b))
print(type(c))
print(type(d))

#Write a program to swap two variables
a1=3
a2=4
temp=a1
a1=a2
a2=temp
print(a1,a2)

num1=5
num2=3
num1,num2=num2,num1
print(num1,num2)

# Write a program to take float input and convert it to integer.
a=float(input("enter a number"))
print(int(a))
# Write a program to check whether a number is even or odd.
a=int(input("enter a number"))
if(a%2==0):
    print("even number")
else:
    print("odd number")

# Write a program to find square and cube of a number.
b=int(input("enter a number"))
print(b**2)