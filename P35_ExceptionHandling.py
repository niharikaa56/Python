# a=input("enter the number")
# print(f"multiplication table of {a} is")

# try:
#  for i in range(1,11):
#     print(f"{int(a)} X {i}={int(a)*i}")
# except Exception as e:
#   print("sorry error have occured",e)

# print("Some imp line of the program")
# print("end of the loop")

try:
    num=int(input("enter a number"))
    a=[6,8]
    print(a[num])
except ValueError:
    print("number entered is not a integer")
except IndexError:
    print("index error")
 