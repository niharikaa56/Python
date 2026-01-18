# Write a function to print Hello Python.
def hello():
    print("Hello")

hello()

# Write a function that takes two numbers and returns their product.

def multi(a,b):
    return a*b
print(multi(3,4))

# Write a function to check if a number is even or odd.
def number(num):
    if num%2==0:
        print("Even")
    else:
        print("Odd")

number(5)

# multiple arguments
# Create a function that accepts any number of integers and prints their sum.

def any_num(*numbers):
    # sum=0
    # for i in numbers:
    #     sum =sum+i
        print(sum(numbers))

print(any_num(2,3,4,5))

# Write a function with default argument to print country name.
def country(name="  India"):
     print("Country is : ",name)

country()
country("USA")