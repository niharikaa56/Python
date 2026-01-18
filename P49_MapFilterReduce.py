# MAP
def cube(x):
 return x*x*x

l=[1,2,3,4,5,6]
newl=list(map(cube,l))
print(newl)

def square(a):
 return a*a

num=[2,4,9,25,36]
new_num=list(map(square,num))
print(new_num)

# FILTER
def filter_function(a):
  return a>4

newnewl=list(filter(filter_function,l))
print(newnewl)
def filtersqare(a):
 return a>16
new_num2=list(filter(filtersqare,num))
print(new_num2)


# REDUCE
from functools import reduce
# list of numbers
numbers=[1,2,3,4,5]
# calculate the sum of number using the reduce funcion
def mysum(x,y):
 return x+y
sum=reduce(mysum,numbers)
print(sum)