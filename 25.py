year = int(input("Enter the Year you want to check: "))

if (year%4 == 0 or year%100 == 0) and year%400 == 0:
    print(f"The Year {year} is a Leap Year")
else:
    print(f"The Year {year} is not a Leap Year")