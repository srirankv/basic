rows = int(input("Enter the Rows: "))
n = rows
for row in range(rows):
    print(*(["* "]*n))
    n -= 1