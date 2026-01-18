class Student:
    def set_marks(self,marks):
        self.marks=marks

    @staticmethod
    def pass_fail(marks):
        if marks>=40:
            print("pass")
        else:
            print("fail")

s1=Student()
s1.set_marks(80)

Student.pass_fail(75)