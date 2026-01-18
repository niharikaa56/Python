# DATA TYPES IN PYTHON
x1=1
name="niharika"
#  complex data type
x = 5e3
print(x)
# e" to indicate the power of 10.

p=4j
print(p)
# Complex numbers are written with a "j" as the imaginary part:

# you can convert from one type to another with the int(), float(), and complex() methods:

num1=7
num2=9.4
num3=5j

# convert int to float
a=float(num1)
print(a,type(a))
# convert float to int
b=int(9.4)
print(b,type(b))
# convert int to complex
c=complex(num1)
print(c,type(c))

# convert float to complex
d=complex(9.4)
print(d,type(d))
# you cannot convert complex numbers into another number type.
# convert complex to int and float
# e=int(num3)
# f=float(num3)
# print(e,f,type(e),type(f)) this will thrwo error

print("hello johny ,thanks for 'waiting'")
print('hello johny ,thanks for "waiting" ')

# multiline strinh
multi=("""
Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.""")
print(multi)