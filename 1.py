import math

nums = list(map(int, input("Please Enter numbers you want to multiply: ").split()))

mul = math.prod(nums)

if(mul < 1000):
    print(f"The value of numbers you want to multiply is less than 1000 hence the value is: {mul}")
else:
    print("Value is > 1000 so cant give you the value")