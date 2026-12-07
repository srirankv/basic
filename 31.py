limit = int(input("Enter the final Limit: "))
prime = []
for num in range(2,limit+1):
    count = 0
    for i in range(1,num+1):
        if num%i == 0:
            count += 1

    if count == 2:
        prime.append(num)

print(f"Total Number of Prime is: {prime[::2]}")