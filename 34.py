rows = int(input("Enter the Rows: "))
for row in range(rows,0,-1):
    print(*range(row,0,-1))