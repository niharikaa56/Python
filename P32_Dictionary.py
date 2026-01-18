dict={
    # "niharika":"human name",
    # "spoon":"object"
    567:"shanaya",
    344:'neha',
    244:"rahul"
}
print(dict[567])
print(dict)
print(dict.get('name2'))

# acess multiple values
print(dict.keys())

for key in dict.keys():
    print(dict[key])

print(dict.values())

print(dict.items())