# read mode
f=open('myfile.txt','r')
# print(f)
text=f.read()
print(text)
f.close()

# write mode
f=open('myfile2.txt','w')
f.write("hello,world!")
# f.close()

with open ('myfile2.txt','a') as f:
    f.write("hey ia m inside with")

