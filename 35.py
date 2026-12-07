text = input("Enter the text: ") or "Python3"
count = 0
for char in text:
    if char.isdigit():
        count += 1

if count > 0:
    print(f"True there are {count} digit/digits in the text: {text}")
else:
    print("No There arent any Digits")