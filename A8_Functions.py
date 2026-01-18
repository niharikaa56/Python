#1.Write a function square(n) that returns the square of a number

# def square(n):
#     return n*n

# print("The Square of the number is ",square(6))
# n=int(input("enter a number"))
# print("The Square of the number is ",square(n))

#2.Write a function with default argument name="User" that prints a greeting.
def greet(name="User"):
    print(f"Hello, {name}!")

greet()
greet("arya")

#3.Write a function that takes two numbers and returns the larger one.

def larger(num1,num2):
    if(num1>num2):
        return ("Num1 is greater than Num2",num1)
    else:
        return ("Num2 is greater than Num1",num2)
    
print(larger(5,6))


