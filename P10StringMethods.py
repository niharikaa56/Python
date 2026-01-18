#strings are immutable so even if its converted into uppercase new string is created its not  mutable
a="niharika!!!"
#method to conver uppercase
print(a.upper())
#method to conver lowercase
print(a.lower())
#method to strip 
print(a.rstrip("!"))
#method to replace
print(a.replace("niharika","john"))
#method to split
print(a.split(" "))
#method to convert first letter capital
heading="introduction to Python"
print(heading.capitalize())
#centre method
print(heading.center(30))
#count method
print(a.count("i"))
#endswith method
print(a.endswith("!"))
sttr1="welcome to python"
print(sttr1.endswith("thon"))
#find method if not found it returns -1
print(sttr1.find("to"))
#index() method
print(sttr1.index("to"))
#isalnum() method see if string containe num+alpha
print(sttr1.isalnum())
#isalpha
print(sttr1.isalpha)
#islower method
print(sttr1.islower())
#isupper() method
print(sttr1.isupper())
#isprintable() method
print(sttr1.isprintable())
#isspace
print(sttr1.isspace())

str2="World Health Organization"
print(str2.istitle())
#STARTWITH() METHOD
print(str2.startswith("s"))
#swapcase
print(str2.swapcase())
#title method
print(str2.title())