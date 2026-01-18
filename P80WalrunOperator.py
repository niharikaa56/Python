a=True
print(a:=False)

numbers=[1,2,3,4,5]
while(n:=len(numbers)>0):
    print(numbers.pop())

# /Walrun Operator :=
happy=False
print(happy)

print(happy:=True)

foods=list()
while True:
     food=input("what do u like")
     if food=="quit":
          break
     foods.append(food)

# /using walrun
foods=list()
while(food:=input("enter what u like")) !="quit":
     foods.append(food)
     
