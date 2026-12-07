limit = int(input("Enter the Limit: "))
square = {num: num**2 for num in range(1,limit+1)}
print(square)