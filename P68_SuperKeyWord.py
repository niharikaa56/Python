class ParentClass:
    def parent_method(self):
        print("This is Parent Method")

class ChildClass(ParentClass):
    def parent_method(self):
        print("nihaa")
    def child_method(self):
        print("this is the child method")
        super().parent_method()
 
child_obj = ChildClass()
child_obj.child_method()
child_obj.parent_method()