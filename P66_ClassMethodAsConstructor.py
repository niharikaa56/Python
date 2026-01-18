class Emplaoyee:
    def __init__(self,name,salary):
        self.name=name 
        self.salary =salary
        
    @classmethod
    def fromstr(clas,string):
        return clas(string.split("-")[0],string.split("-")[1])

e1=Emplaoyee("Niharika",12000)
print(e1.name)
print(e1.salary)

string ="john-12000"
e2=Emplaoyee.fromstr(string)
print(e2.name)
print(e2.salary)