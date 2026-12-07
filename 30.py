text = "apple banana apple cherry banana apple"

for word in text.split():
    print(f"{word}: {text.count(word)}", end = " ")