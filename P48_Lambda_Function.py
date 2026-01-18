# def double(x):
#     return x*2

double=lambda x:x*2
print(double(6))

cube=lambda x:x*x*x
print(cube(2))

add=lambda x,y:x+y
print(add(2,3))

avg=lambda x,y,z:(x+y+z)/3
print(avg(3,4,5))


def appl(fx,value):
    return 6+fx(value)
print(appl(cube,2))