# Raise error if age is less than 18.
age=int(input("enter your age"))
if age<18:
    raise ValueError("age must be 18 atleast")