numbers = [12, 7, 34, 21, 5, 10, 8, 3, 19, 2]
list1 = []
list2 = []

for num in numbers:
    if num%2 == 0:
        list1.append(num)
    else:
        list2.append(num)

print(f"Even Numbers: {list1}")
print(f"Odd Numbers: {list2}")