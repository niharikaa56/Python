
# map() applies a function to every element of a list.
# map(function, iterable)
# Q1. Use map() to square all numbers in a list.
nums=[2,6,12]
result=list(map(lambda x:x*x,nums))
print(result)

# Q2. Convert all strings in a list to uppercase using map().
lst=["riya","niharika","ajay"]
upper=list(map(lambda lst: lst.upper(),lst))
print(upper)

def to_upper(s):
    return s.upper()

words = ["python", "java", "html"]
result = list(map(to_upper, words))
print(result)

# Q3. Add 5 to each number using map() and lambda.
num=[2,3,4,5,6]
add=list(map(lambda num:num+5,num))
print(add)
# Q4. Convert list of strings ["1","2","3"] to integers using map().
str=["1","2","3"]
new=list(map(int,str))
print(new)


