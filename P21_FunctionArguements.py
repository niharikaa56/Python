# 1. Function without arguments and without return value
def greet():
    print("Hello, Welcome to Python!")

greet()


# 2. Function with arguments and without return value
def add(a, b):
    print("Sum =", a + b)

add(10, 20)


# 3. Function without arguments and with return value
def get_number():
    return 50

num = get_number()
print("Returned number =", num)


# 4. Function with arguments and with return value
def multiply(x, y):
    return x * y

result = multiply(5, 4)
print("Multiplication =", result)


# 5. Default argument function
def student(name, course="BCA"):
    print("Name:", name)
    print("Course:", course)

student("Niharika")
student("Amit", "B.Sc")


# 6. Keyword argument function
def details(name, age):
    print("Name:", name)
    print("Age:", age)

details(age=20, name="Riya")


# 7. Variable length argument function
def total(*numbers):
    sum = 0
    for n in numbers:
        sum += n
    print("Total =", sum)

total(10, 20)
total(1, 2, 3, 4, 5)


# 8. Lambda (Anonymous) function
square = lambda x: x * x
print("Square =", square(6))
