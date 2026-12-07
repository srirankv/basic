num_list = [10, 20, 33, 46, 55]

final_list = list(filter(lambda x: x%5 == 0, num_list))

print(f"Original List is: {num_list}")
print(f"Final List is: {final_list}")