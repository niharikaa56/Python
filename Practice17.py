# Create a list of 5 integers and print it.
num=[1,2,3,4,5]
print(num,type(num))

# Take 5 values from the user and store them in a list.
value=input("enter any 5 integers")
new_value=list(value)
print(type(new_value))

######Find the length of a list without using len().
lst = [1, 2, 3, 4]
count = 0
for _ in lst:
    count += 1
print(count)

# Print all elements of a list using a for loop.
num=[2,4,5,6,7]
for i in num:
 print(i)
# Print only even numbers from a list.
numb=[2,4,5,6,7]
for i in num:
 if i%2==0:
   print(i)

# Find the sum of all elements in a list.
# lst2=[10,20,30,40]
# sum=0
# for i in lst2:
#   sum+=i
#   print(sum)

# Find the largest and smallest element in a list.
lst2=[10,20,40,30]
largest=0
for num in lst2:
  if num>largest:
    largest=num
    
print(largest)

smallest=0
for num in lst2:
  if num<smallest:
    smallest=num

print(smallest)
