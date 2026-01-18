# The time module in Python is used to work with time-related tasks like:
# Getting current time
# Delays in program
# Measuring execution time
# Formatting time
import time

# 1.Current Time (Timestamp) : Gives current time in seconds since 1 Jan 1970 (called Epoch time)
t=time.time()
print(t)

# 2.Convert Time to Readable Format
now=time.ctime()
print(now)

# 3. Local Time (Detailed)
lt=time.localtime()
print(lt)
print(lt.tm_year)
print(lt.tm_hour)
print(lt.tm_mon)

# 4.Sleep (Delay Program)
print(4)
delay=time.sleep(4)
print("this is run after 4 sec")

# 5. Format Time (strftime)
now=time.localtime()
formatted_time=time.strftime("%d-%m-%Y %H:%M:%S",now)
print(formatted_time)

# 6. Measure Execution Time
start=time.time()
for i in range(1000000):
    pass
end=time.time()
print("time taken",end-start)