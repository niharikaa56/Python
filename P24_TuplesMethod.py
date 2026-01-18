tup=("niha","raha","saha","suha")

#count method : Returns the number of times a specified value appears in the tuple.
print(tup.count("saha"))

#index:Returns the index of the first occurrence of the specified value.
print(tup.index("suha"))

# len()	: Length of tuple
print(len(tup))

# max()	Maximum element
print(max(tup))

# min()	Minimum element
print(min(tup))

# sum()	Sum of 
tupl=(1,2,3,4)
print(sum(tupl))

# sorted()	Sorts tuple (returns list)
print(sorted(tup))

# tuple()	Convert into tuple
list=[1,2,3,4,5]
print(tuple(list))

# any()	True if any element is true
print(any(tup))

# all()	True if all elements are true
print(all(tup))

#merge tuples
new=tup+tupl
print(new)