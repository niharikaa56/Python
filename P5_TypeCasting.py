#the conversion of one data type into other is called as typecasting 
# 1.explicit 2.implicit

#basic typecasting
a="1"
b="2"
print(a+b) #this will give output 12
print(int(a)+int(b))  #this will give output 3

#Explictit mein khud conversion krungi toh explicit
#example
string="15"
number =7
string_number=int(string)
sum=number+string_number
print("the sum of both number is ",sum)

#Implictit python khud conversion krega toh implicit
#example
c=1.9
d=8
print(c+d)
#in this float and int is converted to float automatically by python