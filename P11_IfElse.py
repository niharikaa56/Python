#if else statement
a=int(input("enter your age"))
print("your age is",a)

if(a>18):
    print("you can drive")
else:
    print("you cannot drive")

#elif statements
budget=200
price=int(input("enter your price"))
if(budget>price):
    print("you can buy this")
elif(budget==price):
    print("you can buy this still")
else:
    print("sorry u cannot buy this its overprice for your budget")
