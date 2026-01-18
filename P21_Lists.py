#List in python are ordered collection of data types,list are changeable
marks=[3,5,6,"niharika",True]
print(marks)
print(type(marks))

#indexing in list start from 0
print(marks[0])
print(marks[1])
print(marks[2])
print(type(marks[4]))

#negative indexing in list
print(marks[-3])
# print(marks[len(marks)-3])=5-3=2 in 2 number is 6

#check whether an element is presnt in the list or not
if "6" in marks:  #yah pr 6 string hai aur list mein 6 int hai isliye nhi milega
    print("yes")
else:
    print("no")

if "arika" in "niharika":
    print("yes")


#print list

print(marks)
print(marks[1:-1])
print(marks[1:4:2])
print(marks[:])

#List  Comprehensions
lst=[i*i for i in range(4)]
print([lst])
lst=[i*i for i in range(4) if i%2==0]
print([lst])