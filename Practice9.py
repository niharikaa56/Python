# 11.	Write a program to print numbers from 1 to 10.
for i in range(1,11):
    print(i)
# 12.	Write a program to print even numbers between 1 to 50.
for i in range(1,51):
    if i%2==0:
        print(i)
# 13.	Write a program to calculate the sum of first n natural numbers.
n=int(input("enter the  number you want sum upto"))
sum=0
for i in range (1,n+1):
    sum+=i
   
print(sum)
# 14.	Write a program to find the factorial of a number.
n1=int(input("enter the  number you want factorial upto"))
fact=1
for i in range(1,n1+1):
    fact=fact*i
print(fact)

# 15.	Write a program to generate the multiplication table of a given number.
num=int(input("enter the table"))
for i in range(1,11):
    table=num*i
    print(f'{num}X{i}={table}')

