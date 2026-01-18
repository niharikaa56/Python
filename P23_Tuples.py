#TUPLES IN PYTHON : these are ordered collection of data not able to change
tup=(1,5,6,True)
print(type(tup),tup)

tup1=(1)
print(type(tup1),tup1) #this will show type as int so it avoid confusion leave a comma to be tuples

tup1=(1,)
print(type(tup1),tup1)
# tup[0]=90
# print(tup) its not changable

print(tup[0])
print(tup[1])
print(tup[2])
print(tup[-3])

if 342 in tup:
    print("yes it is present")
else:
    print("no")


tup2=tup[1:4]
print(tup2)