# Create a set with elements: 10, 20, 30, 40.

num={10,20,30}
# Add element 50 to a set.
num.add(50)
print(num)
print(type(num))
# Remove element 20 using remove() : If element is not present, it gives an error
num.remove(20)
print(num)
# Remove element 30 using discard(). : If element is not present, no error
num.discard(30)
print(num)
# Clear all elements of a set.
# num.clear()
# print(num)
# Check if 40 is present in the set.
if 40 in num:
    print("yes present")
else:
    print("no not present")
# Find length of a set.
print(len(num))
# Convert list [1,2,2,3,4,4,5] to a set.
lst=[1,2,2,3,4,4,5]
s=(set(lst))
print(type(s))
# Iterate through a set and print elements.
for i in num:
    print(i)
# Copy a set into another set.
a={10,20}
b=a.copy()
print(a)
print(b)

# Find union of {1,2,3} and {3,4,5}.
a={1,2,3}
b={3,4,5}
print(a.union(b))
# Find intersection of {1,2,3} and {2,3,4}.
print(a.intersection(b))
# Find difference between {1,2,3,4} and {2,4}.
c={1,2,3,4}
d={2,4}
print(c.difference(d))
# Find symmetric difference between {1,2,3} and {3,4,5} : Elements that are in either set, but not in both.
e={1,2,3}
f={3,4,5}
print(e.symmetric_difference(f))
# Check if {1,2} is subset of {1,2,3}.
a1={1,2}
b1={1,2,3}
# Check if {1,2,3} is superset of {1,2}.
print(a1.issubset(b1))
# Check if two sets are disjoint. :isdisjoint() checks whether two sets have no common elements.
print(a1.isdisjoint(b1))
# Update set {1,2} with {3,4}.
a={1,2}
b={3,4}
a.update(b)
print(a)
