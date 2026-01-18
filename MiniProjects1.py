#Student Result Management System

marks=[90,45,60,80,92]
subject=("Physics","Chemistry","Biology","Maths","IT")

print(f"subject  : {subject}")
print(f" marks  : {marks}")
def calculate():
    sum=0
    for i in marks:
        sum=sum+i
    print("total : ",sum)
    
calculate()

def highest():
    print("highest",max(marks))

highest()