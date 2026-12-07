import time
limit = int(input("Enter the Timer Limit: "))

for i in range(limit,-1,-1):
    print(f"{i}.....")
    time.sleep(1)
time.sleep(2)
print("Rocket Launched!")
time.sleep(2)