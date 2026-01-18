# Set Methods

#1. add() : Adds a single element
s={1,2}
s.add(3)
print(s)

# 2.update() : Adds multiple elements
s.update([3,4,5])
print(s)

# 3.remove() : Removes an element ( error if not found)
s.remove(2)
print(s)

# 4.discard() : Removes an element ( no error if not found)
s.discard(2)
print(s)

# 5.pop() : Removes a random element
s.pop()
print(s)

#  6. clear() : Removes all elements
s.clear()
print(s)

# 7.copy() : Creates a copy of the set
new_set = s.copy()
print(new_set)

# Mathematical Set Methods

# 8. union() : Combines elements of two sets
s1={1,2,3}
s2={2,3,4,5}
print(s1.union(s2))

# 9. intersection() :Common elements
print(s1.intersection(s2))

# 10.symmetric_difference() :Elements NOT common
print(s1.symmetric_difference(s2))

# 11.difference(): Elements present in first set only
print(s1.difference(s2))

# Relationship Methods

# 12.issubset()
a = {1, 2}
b = {1, 2, 3}
print(a.issubset(b))

# 13.issuperset()
print(b.issuperset(a))

# 14.isdisjoint() :Checks if no common elements
print(b.isdisjoint(a))