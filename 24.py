terms = int(input("Enter Number of Terms you Want: "))

first  = 0
second = 1
sum = 0
if terms > 2:
    print(f"{first}, {second}", end = ", ")
    for i in range(terms-2):
        sum = first+second
        first = second
        second = sum
        print(sum, end = ", ")
elif terms == 1:
    print(first)
else:
    print(f"{first}, {second}", end = ", ")
