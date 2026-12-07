text = input("Enter the text: ") or "hello world from python"
# result = ""
# for word in text.split():
#     result = result + " " + word.capitalize()

# print(f"Capitalized Text is: {result}")

result = []
for word in text.split():
    result.append(word.capitalize())

final_result = " ".join(result)
print(final_result)


