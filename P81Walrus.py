# # Use walrus operator to take input and check if it is greater than 10.
# if(n:=int(input("enter a number")))>10:
#     print("its greater")
# else:
#     print("no not")
# Write a program that keeps asking numbers using walrus operator until user enters -1.
while(num:=int(input("enter numbers")))!=-1:
    print("you entered",num)
print("loop end")
# Use walrus operator to store length of a string and check if it is even.
if(str:=len(input("enter a string")))%2==0:
    print("even",str)
else:
    print("odd",str)


