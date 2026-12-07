sal = float(input("Enter your Salary: "))

tax = 0
if sal > 20000:    
    tax = 1000 + ((sal-20000)*0.2)
elif sal > 10000:
    tax = (sal-10000)*0.1
else:
    tax = 0

print(f"For the Salary: {sal} there is Tax: {tax}")
