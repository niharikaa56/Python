import math
resuult=math.sqrt(9)
print(resuult)

from math import sqrt,pi
result=sqrt(9)*pi
print(result)

from math import *
result=sqrt(9)*pi
print(result)

# AS keyword
import math as m
result=m.sqrt(9)*m.pi
print(result)

# dir function
print(dir(math))
print(type(math.nan))

from niharika import welcome,niharika

welcome()
print(niharika)

from niharika import * 

welcome()
print(niharika)

import niharika as n

n.welcome()
print(n.niharika)