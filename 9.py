vowel = "aeiou"
s = input("Enter String: ")

count = 0

for char in s.lower():
    if char in vowel:
        count += 1

print(f"Total Vowels Count: {count}")