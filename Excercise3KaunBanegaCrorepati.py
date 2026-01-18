#create a program capable of displaying questions to the user like kbc
#use list data types to store the questions and correct answer
#display the final amount the person is takin home after playing the game


questions = [
    "1. What is the capital of India?",
    "2. Which language is used for web development?",
    "3. Who is known as the father of Python?"
]

options = [
    ["A. Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
    ["A. Python", "B. HTML", "C. Java", "D. All of these"],
    ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Elon Musk"]
]

answers = ["A", "D", "C"]
money = [1000, 2000, 5000]

won_amount = 0

for i in range(len(questions)):
    print("\n", questions[i])
    
    for option in options[i]:
        print(option)


    user_answer = input("Enter your answer (A/B/C/D): ").upper()
    if user_answer == answers[i]:
        print("Correct Answer! 🎉")
        won_amount = money[i]
    else:
        print("Wrong Answer ❌")
        break
print("\nYou are taking home ₹", won_amount)
