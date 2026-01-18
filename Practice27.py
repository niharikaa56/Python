def greet():
    print("Hello Student")

print("This always runs")

if __name__ == "__main__":
    print("This runs only when file is executed directly")
    greet()

# Write a file that:

# Has a function welcome()

# Prints "Imported Mode" if imported

# Prints "Direct Run Mode" if run directly

def welcome():
    print("Hey programmerss")
if __name__=="__main__":
    print("Direct Run Mode")
else:
    print("Imported Mode")