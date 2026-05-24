import time 
value = int(input("Enter the time value: "))
unit=input("choose unit( s = seconds, m = minutes, h = hours): ")
if unit=="h":
    my_time =value*3600
elif unit=="m":
    my_time =value*60
elif unit=="s":
    my_time =value
else:
    print("Invalid unit!")

for x in range(my_time,0,-1):
    seconds=x%60
    minutes=int(x/60)%60
    hours=int(x/3600)
    print(f"{hours}:{minutes}:{seconds}")
    time.sleep(1)
    

print("TIME'S UP")