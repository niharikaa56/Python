#1.Create a list of 5 numbers and print the largest and smallest number.
number=[5,6,9,6,17,5,6]
print(max(number))
print(min(number))

#2.Write a program to count how many times a given element appears in a list.
print(number.count(5))

#3.Given a list [10, 20, 30, 40]: # add 50,remove 20, sort the list

lst=[10,30,20,40]
# print(lst.append(50))
lst.append(50)
print(lst)

lst.remove(20)
print(lst)

lst.sort()
print(lst)

# Q4. Write a program that counts how many times 5 occurs in a list.
num=[2,2,2,3,4,5,2]
print(num.count(2))