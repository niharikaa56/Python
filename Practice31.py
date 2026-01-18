# Q1. Find sum of a list using reduce().

from functools import reduce
nums = [1,2,3,4]
total = reduce(lambda a,b: a+b, nums)
print(total)   # 10

# Q2. Find product of all numbers.
product=reduce(lambda a,b:a*b,nums)
print(product)
# Q3. Find maximum number using reduce().
max=reduce(lambda a,b:a if a>b else b,nums)
print(max)
# Q4. Join list of strings into one string.
words = ["Hello", "World", "Python"]
str_Words=reduce(lambda a,b:a+""+b,words)
print(str_Words)
# Q5. Find smallest number using reduce().
min=reduce(lambda a,b:a if a<b else b,nums)
print(min)



