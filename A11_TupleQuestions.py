#1.Create a tuple and check whether an element exists in it.
tup=(2,3,4,5,6)

element=2
if element in tup:
        print("yes it exist")
else:
        print("no it not exist")
  
#2.Write a program to unpack a tuple (10, 20, 30) into three variables.
tup2=(10,20,30)
for i in tup2:
        print(i)
    
#3.Q13. Convert a list [1, 2, 3, 4] into a tuple.
lst=[1,2,3,4]
tupp=tuple(lst)
print(tupp,type(tupp))

#4.Given a tuple (5, 6, 7, 5, 5, 8): find how many times 5 occurs ,  find the index of 7

tup3=(5,6,7,5,5,8)
print(tup3.count(5))
print(tup3.index(7))