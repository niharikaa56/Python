class Student:
    college_name="ABC college"
    name="anonymous" #class attributes
    # default constructors
    def __init__(self):
      pass

    # paramaterized constructors  
    def __init__(self,fullname,marks):
      self.name=fullname  #object attributes
      self.marks=marks
      print("adding new student in database")
    
s1=Student("karan",89)
s2=Student("niharika",22)
print(s1.name,s1.marks)
print(s2.name,s2.marks)
