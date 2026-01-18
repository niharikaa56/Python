# 26.	Write a program to create a list and display all elements.
lst=[2,3,5,7,9]
print(lst)
# 27.	Write a program to find the largest and smallest element in a list.
largest=lst[0]
for i in lst:
    if i>largest:
        largest=i
print(largest)
smallest=lst[0]
for i in lst:
    if i<smallest:
        smallest=i
print(smallest)
# 28.	Write a program to find the sum of list elements.
sum=0
for i in lst:
    sum+=i
print(sum)
# 29.	Write a program to separate even and odd numbers from a list.
new_lst=[2,3,5,6,18]
even=[]
odd=[]
for i in new_lst:
    if (i%2==0):
        
        print("even numbers are :",i)
        
for i in new_lst:
    if (i%2!=0):
        print("odd numbers are",i)


      
# 30.	Write a program to reverse a list without using reverse().

# Reverse a list without using reverse()

numbers = [10, 20, 30, 40, 50]
# reversed_list = []

# for i in range(len(numbers) - 1, -1, -1):
#     reversed_list.append(numbers[i])

# print("Reversed list:", reversed_list)

rev_lst=[]
for i in range(len(numbers)-1,-1,-1):
 rev_lst.append(numbers[i])
print(rev_lst)