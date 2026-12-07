import time
with open("notes.txt", "w") as file:
    file.write("Hello, This is my first note\n")
    file.write("Python File Handling is weird\n")
    file.write("End of File\n")

print("Reading File Contents")
time.sleep(2)
with open("notes.txt", "r") as file:
    content = file.read()
    print("Presenting Content")
    time.sleep(2)
    print(content)