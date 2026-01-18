num=int(input("enter a number"))
if(num<0):
    print("num is less than zero")
elif(num==0):
    print("num is zeroo")
elif(num>0 and num<10):
    print("number is btw 1-10")
elif(num>10 and num<20):
    print("num is between 11-20")
elif(num>20):
    print("num is above twenty")
else:
    print("enter valid number please")