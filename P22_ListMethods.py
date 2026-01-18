l=[11,45,2,4,6]
print(l)

#append method : add element in the end
l.append(7)
print(l)

# sort method: ascending order sort
l.sort()
print(l)

#sort method: descending order sort
l.sort(reverse=True)
print(l)

#reverse method : reverse the original list
l.reverse()
print(l)

#index
print(l.index(11))
print(l)

#count method : how many times it repears
print(l.count(11))

#copy method
m=l.copy()
m[0]=0
print(l)

#insert method
l.insert(1,899)
print(l)

#extend method
n=[900,1000,1100]
l.extend(n)
print(l)