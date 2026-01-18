# # 1.ValueEroor Questions
# try:
#     s=input("enter a number")
#     n=int(s)
# except ValueError:
#     print("enter numbers only")

# 2.Ask user age if age is negative raise value error
try:
    age=int(input("enter your age"))

    if age <0 :
        raise ValueError("age cannot be negative")
    
    print("your age is",age)

except ValueError as e:
    print("error")

try:
    marks=int(input("enter a number from 0-100"))
    if marks>100:
        print("invalid")
except ValueError:
    print("enter correct number between 0-100")

marks=int(input("enter a number from 0-100"))
if marks>100:
    raise ValueError("ENTER BETWEEN 0-100")