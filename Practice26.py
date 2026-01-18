# SEEK AND TEEL METHOD

f = open("dataa.txt", "w+")
f.write("Python File")

print("Pointer at:", f.tell())  # after writing

f.seek(5)                       # move to start
print("After seek, pointer at:", f.tell())

print("Reading:", f.read())
f.close()


