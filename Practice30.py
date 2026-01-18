# filter() selects elements that satisfy a condition.
#filter(function, iterable)

# Q1. Filter even numbers from a list

even=[23,4,5,67,89,90]
even_print=list(filter(lambda x:x%2==0,even))
print(even_print)

# Q2. Filter numbers greater than 10.
num=[2,40,15,18,-6,-3]
new_num=list(filter(lambda x:x>10,num))
print(new_num)

# Q3. Filter words with length > 4.
word=["heya","hii","hello"]
new_words=list(filter(lambda x: len(x)>4,word))
print(new_words)
# Q4. Filter negative numbers.
negative=list(filter(lambda x:x<0,num))
print(negative)
# Q5. Filter names that start with "A".
names = ["Alice", "Bob", "Arjun", "Maya", "Anita"]

a_names = list(filter(lambda name: name.startswith("A"), names))

print(a_names)
