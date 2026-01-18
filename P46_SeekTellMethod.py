with open('file.txt', 'r') as f:
    print(type(f))      # file is open
    
    f.seek(10)          # move cursor
    print(   f.tell())   
    data = f.read(5)    # read 5 characters
    print(data)         # print data

# file closes here automatically

with open('sample.txt','w') as f:
    f.write('Hello World!')
    f.truncate(5)

with open('sample.txt','r') as f:
    print(f.read())

