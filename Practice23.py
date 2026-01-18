# Print index and value of a list.
fruits=["apple","banana","mango"]
for index,fruits in enumerate(fruits):
    print(index,fruits)

# Print only even index values.
number=[2,3,4,5,6,7,8]
for index,number in enumerate(number):
    print(index,number)
# Start index from 1 using enumerate.
numbers = [10, 20, 30, 40]

# Start index from 1
for index, number in enumerate(numbers, start=1):
    print(index, number)

# Print word positions from a sentence.
sentance="niharika is good girl but a naughty kid"
words=sentance.split()
for i ,words in enumerate(words,start=1):
    print(f"Words{i}:{words}")


 