import time
current_time=time.strftime("%H:%M:%S")
current_hour=int(time.strftime("%H"))
if(current_hour<12):
    print("Good Morning")
elif(current_hour>12 and current_hour<17):
    print("Good Afternoon")
elif(current_hour>17 and current_hour<20):
    print("Good Evening")
else:
    print("good night")

print("Current time is :",current_time)

