# Import math module and use square root.
import math
res=math.sqrt(4)
print(res)
# Import random and generate random number.
import random
print(random.randint(1,10))
import random as r
print(r.choice([10, 20, 30]))
# Import only pi from math.
import math
from math import pi
print(pi*2)
# Create your own module and import it.
# import P41_Import

import platform
x=platform.system()
print(x)

import sys
print(sys.builtin_module_names)

import os
# Get current direct
print(os.getcwd)
# 
print(os.listdir())
# print(os.mkdir("Data2"))
# print(os.rename("Data2","Disco"))
print(os.remove("Disco"))