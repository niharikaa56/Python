import argparse
import sys

obj=argparse.ArgumentParser()

obj.add_argument('--x',type=int,default=2,help='this is x')
obj.add_argument('--y',type=int,default=3,help='this is y')
obj.add_argument('--sum',type=int,help='this is sum of x&y')

arg=obj.parse_args()

arg.sum=arg.x+arg.y

sys.stdout.write(str(arg.sum))
