# STRING
# 1.Length of string
fruit="banana"
print(len(fruit))
for a in fruit:
    print(a)

# To check if a certain phrase or character is present in a string, we can use the keyword in.
print("na" in fruit)

# To check if a certain phrase or character is NOT present in a string, we can use the keyword not in.
print("na" not in fruit)

# Slicing method
msg="I love You"
print(msg[2:3])
print(msg[1:])
print(msg[:7])
print(msg[-5:-1])

# String Modification using methods
a="Horse"
print(a.upper())
print(a.lower())
b= "Hello, World!"
print(b.split(",")) 

print(a.strip())
print(a.replace("o","h"))

# String Concatenation
first="Hello"
last="World"
print(first+" "+last)

# String Format
age=21
print(f"Hey i am niharika and i am {age} years old")
print(f"Hey i am niharika and i am {age:.2f} years old")
print(f"Hey i am niharika and i am {12*2} years old")

# Escape Character
print("Johnny johnny yes papa \"eating \"sugar no papa")
print("Johnny johnny yes papa \\eating sugar no papa")
print("Johnny johnny yes papa \n eating sugar no papa")
print("Johnny johnny yes papa \r eating sugar no papa")
print("Johnny johnny yes papa \t eating sugar no papa")
print("Johnny johnny yes papa \b eating sugar no papa")
print("Johnny johnny yes papa \f eating sugar no papa")
print("Johnny johnny yes papa \ooo eating sugar no papa")

# boolean
x = "Hello"
y = 15

print(bool(x))
print(bool(y))

print(bool(False))
print(bool(None))
print(bool(0))
print(bool(""))
print(bool(()))
print(bool([]))
print(bool({}))

def result():
    return True
if result():
    print("yes")
else:
    print("no")