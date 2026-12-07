num1 = input("Enter Number: ")
num2 = num1[::-1]

if num1 == num2:
    print(f"The Number {num1} is a palindrome")
else:
    print(f"The Number {num1} is not a palindrome")