n = int(input("Enter the number you want factorial for: "))
factorial = 1
for i in range(1,n+1):
    factorial *= i

print(f"Factorial of {n} is {factorial}")