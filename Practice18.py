# Use append() to add an element at the end of a list.
lst=[1,2,3,4,5,6]
(lst.append(2))
print(lst)

# Use insert() to add an element at a specific position.
lst.insert(1,3)
print(lst)

# Use extend() to merge two lists.
lst2=[30]
lst.extend(lst2)
print(lst)

# Remove a specific element using remove().
lst.remove(2)
print(lst)

# Remove the last element using pop().
lst3=[2,3]
lst3.pop()
print(lst3)


# Clear all elements from a list using clear().
lst3.clear()
print(lst3)

# Count how many times an element appears using count().
lst.count(2)
print(lst)

lst.sort ()
lst.sort(reverse=True)

# Create a tuple and print its length.
tup=(2,4,2,6,7)
print(len(tup),type(tup))
# Find index of an element in a tuple.
print(tup.index(4))
# Count how many times a value appears.
print(tup.count(2))