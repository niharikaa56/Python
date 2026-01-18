# Exception is nothing but runtime error and if occurs due to incorrect implementation of logic
# Real-Life ex-insuffient balance show when we try to pay when we pay more than our balance
# Exception handling : mechanism thru which we can handles run time error
# 1.try 2.Except 3.else

# 1.Write a program that takes two numbers and prints their division. Handle division by zero.
a=int(input("enter first number"))
b=int(input("enter second number"))
try :
    c=a/b  #here error will occur hence code will run except not this 
    print(c)
except:
    print("Number cannot divide by zero")  #this show reason

else:
    print("hey im done with you")

# 2.Take an integer input and print its square. Handle invalid input.
try:
    n=int(input("enter a number to find the square"))
    square=n*n
    print(square)
except ValueError:
    print("invalid input")

# 3.Access an index in a list given by the user. Handle index error.
num2=[2,4,6,8]
try:
    print(num2[6])
except:
    print("Index is out of range")

try:
    num=int(input("enter the index"))
    print(num2[num])
except IndexError:
    print("invalid index,index ranges from  0 to",len(num2)-1)

# 4.Convert a string to integer and handle value error.
name=input("enter a name")

try:
    str=input("enter a number")
    num=int(str)
except ValueError:
    print("cannot convert")