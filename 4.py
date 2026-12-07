def remove_chars(s,n):
    new_string = s[n:]
    return new_string

s,n = input("Please Enter the String and the number until where you want to remove:  ").rsplit(" ",1)

print(f"New String is : {remove_chars(s,int(n))}")