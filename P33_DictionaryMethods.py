# Dictionary Methods

student = {
    "name": "Niharika",
    "course": "BCA",
    "year": 2
}

# keys() → Returns all keys
print(student.keys())

# values() → Returns all values
print(student.values())

# items() → Returns key–value pairs
print(student.items())

# get(key) → Returns value of key (no error if key not found)
print(student.get("age", "Not Found"))


# update() → Adds or updates key–value pairs
student.update({"year": 3, "city": "Delhi"})
print(student)

# pop(key) → Removes the given key

student.pop("year")
print(student)

# popitem() → Removes the last inserted key–value pair
student.popitem()
print(student)

# clear() → Removes all items from dictionary
student.clear()
print(student)

# copy() → Creates a copy of dictionary
new_dict = student.copy()


# setdefault(key, value) → Returns value of key; adds it if missing
student.setdefault("gender", "Female")
