class Employee:
    def __init__(self):
        self.name="niharika"
    pass
a=Employee()
print(a.name) #public acess anywhere

class Employee:
    def __init__(self):
        self.__name="niharika" #__name is private now
    pass
a=Employee()
# print(a.name) #private cannot be access now

# method to access private35edsf
print(a._Employee__name) #can be access indirectly

print(a.__dir__())