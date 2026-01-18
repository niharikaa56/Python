# Create a class Box with attribute length.
# Overload + to add lengths of two boxes
class Box:
    def __init__(self,length):
        self.length=length
    def __add__(self,other):
        return self.length+other.length
b=Box(2)
c=Box(3)
print(b+c)
# Create a class Number with attribute value.
# Overload - to subtract two objects.
class Number:
    def __init__(self,num):
        self.num=num
    def __sub__(self,other):
        # self.other=other
        return self.num-other.num
    
n=Number(4)
m=Number(4)
print(m-n)
# Create a class Marks with attribute score.
# Overload > to compare two students’ marks.
class Mark:
    def __init__(self,score):
        self.score=score
    def __gt__(self,other):
        return self.score>other.score
    
m=Mark(3)
n=Mark(4)
print(m>n)
# Create a class Distance with attribute meter.
# Overload * to multiply distance by a number.
class Distance:
    def __init__(self,meter):
        self.meter=meter
    def __mul__(self,num):
        # self.other=other
        return self.meter*num
    
n=Distance(4)
print(n*4)
