# # 1.Q1. Print current timestamp.
import time
print(time.time())
# # Q2. Print current time in readable format.
now=time.ctime()
print(now)
# Q3. Print only current year, month, and day.
format=time.strftime("%Y-%m-%D")
print(format)