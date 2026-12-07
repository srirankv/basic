num = int(input("Give me a Palindrome Number: "))
temp_num = num
pal_num = 0
while num > 0:
    pal_num = (pal_num*10) + (num%10)
    num = num//10
num = temp_num
if num == pal_num:
    print(f"Yes This {num} is a palindrome")
else:
    print(f"No this {num} is not a Palindrome Number {pal_num}")