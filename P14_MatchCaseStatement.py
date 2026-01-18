x=int(input("enter the value of x:"))

match x:
    case 0:
        print("x is zero")
    case 4:
        print("x is 4")
    case _ if x!=90:
        print("is not 90",x)
    case _ if x!=80:
        print("is not 80",x)
    case _ :
        print(x)
    
