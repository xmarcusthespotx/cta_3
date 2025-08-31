from datetime   import time
#request user to enter current hour based on the 24 hour period
while True:
    try:
        start_hour=int(input("Enter the start hour based on the 24 hour clock (0-23): "))
        if 0 <= start_hour <= 23:
            break
        else:
            print("Invalid input, the start hour must be between 0 and 23")
    except ValueError:
        print("Invalid input please enter hour between 0 and 23 as a whole number")
#request user to enter current minute
while True:
    try:
        start_minute=int(input("Enter the start minute (0-59) : "))
        if 0 <= start_minute <= 59:
            break
        else:
            print("Invalid input please enter minute between 0 and 59")
    except ValueError:
        print("Invalid input please enter minute between 0 and 59 as a whole number")
start_time=time(start_hour,start_minute,0)
#print(f"The start time is {start_time.strftime('%H:%M')}")
#request user to set alarm X hours into the future
while True:
    try:
        alarm_add_hour=int(input("Enter the number of hours (as whole number) you'd like to add to the start time in order to set an alarm: "))
#validate user input
        if alarm_add_hour >= 0:
            break
        else:
            print("Invalid input please enter a positive number of hours to add to the start time")
    except ValueError:
        print("Invalid input please enter a positive number of hours to add to the start time")
#establish and format alarm time hour variable
alarm_time_hour=start_hour+alarm_add_hour
#verify that alarm hour is between 0 and 23
while alarm_time_hour > 23:
    alarm_time_hour=alarm_time_hour-24
#establish set alarm time where only the start time hour has been manipulated
alarm_time=time(alarm_time_hour,start_minute,0)
print(f"Your set alarm time is {alarm_time.strftime('%H:%M')}")
