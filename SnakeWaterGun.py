import random
choices = ["Snake", "Gun", "Water"]

user_input = input("Enter your choice (Snake/Gun/Water): ").capitalize()
computer_input = random.choice(choices)
print("Computer chose:", computer_input)

if(computer_input==user_input):
    print("Its a draw")
elif (computer_input == "Gun" and user_input == "Snake") or \
     (computer_input == "Water" and user_input == "Gun") or \
     (computer_input == "Snake" and user_input == "Water"):
    print("Computer wins")

elif (computer_input == "Snake" and user_input == "Gun") or \
     (computer_input == "Gun" and user_input == "Water") or \
     (computer_input == "Water" and user_input == "Snake"):
    print("User wins")

else:
    print("Invalid input")