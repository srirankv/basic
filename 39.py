with open("notes1.txt","w") as file:
    file.write("Hi Hello How are You\n")
    file.write("Iam Fine, How are You\n")
    file.write("Python is easy isnt it\n")

with open("notes1.txt","r") as file:
    content = file.read()
    new_list = content.split()
    print(f"Total number of words in the File is: {len(new_list)} ")


    #in the answer he used try except