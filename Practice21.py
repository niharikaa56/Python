
# # # Use finally to print “Program Ended” even if error occurs.
try:
    num=int(input("enter a even number"))
    if(num%2==0):
        print("even number")
except:
    print("Enter valid even number")
finally:
    print("program ended")
# # Divide two numbers and use finally to print “Thank You”.
num1=int(input("enter num1"))
num2=int(input('enter num2'))
try:
    print(num2/num1)
except:
    print("enter correct number")
finally:
    print("Thank u")

# Raise error if age is less than 18.
age=int(input("enter your age"))
if age<18:
    raise ValueError("age must be 18 atleast")

# Raise error if password length is less than 6.

try:
    password=(input("enter a password"))
    if len(password)<6:
        raise ValueError("password must be more than 6")
except ValueError as e:
    print("error",e)


# Raise error if number is negative.
num=int(input("enter a number"))
if num<0:
    raise ValueError("do not enter negative number")

print("Number is entered,good")


