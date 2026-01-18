# 31.	Write a program to create a tuple and display its elements.
tup=(2,3,4,5,6)
for i in tup:
    print(i) 
# 32.	Write a program to find the length of a tuple.
numbers = (5, 10, 15, 20, 25)
count = 0

for item in numbers:
    count += 1

print("Length of tuple:", count)

count = 0
for i in tup:
 count+=1
print(count)

# 33.	Write a program to find the maximum and minimum in a tuple.
numbers = (5, 10, 15, 20, 25)
max=numbers[0]
min=numbers[0]
for num in numbers:
   if num>max:
      max=num
      
   if num<min:
      min=num
print("the maxium is",max)
print("the min is ",min)
# 34.	Write a program to convert a tuple into a list.
numbers=list(numbers)
print(type(numbers))
# 35.	Write a program to check whether an element exists in a tuple.


