prevNum = 0
for num in range(10):
    print(f"Current Number: {num}", end = " ")
    print(f"Previous Number: {prevNum}", end = " ")
    print(f"Sum = {prevNum+num}")

    prevNum = num

