# Local and Global Variables

# Create local and global variable with same name.
x=5
print(x)
def new():
    x=3
    print("inside function local x",x)

new()
print("outside function global x",x)

# . File Input Output

# Write data to a file.
f=open('myfile2.txt','w')
f.write("this is new file")

# Read file line by line.
f=open('myfile2.txt','r')
print(f.read())


