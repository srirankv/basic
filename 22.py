def exponent(base,exp):
    final = 1
    for i in range(exp):
        final *= base
    return final

base,exp = map(int,input("Enter Base and Exp: ").split())
print(f"Value of {base}^{exp} is: {exponent(base,exp)}")