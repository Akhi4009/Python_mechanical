# current_choice = ""
# available_parts = ["CPU", "GPU", "RAM", "Motherboard", "Power Supply"]
# computer_parts = []
# valid_choices = [str(i) for i in range(1, len(available_parts) + 1)]
# # print(valid_choices)
# while current_choice != "0":
#     if current_choice in valid_choices:
#         index = int(current_choice) - 1
#         chosen_part = available_parts[index]
#         if chosen_part in computer_parts:
#             print(f"Removing {current_choice} to the list.")
#             computer_parts.remove(chosen_part)
#         else:
#             print(f"Adding {current_choice} to the list.")
#             computer_parts.append(chosen_part)
#         print(f"Your list now contains: {computer_parts}")
#     else:
#         print("Please add options from the list below:")
#         for number,part in enumerate(available_parts, start=1):
#             print(f"{number}: {part}")
#     current_choice = input("Please enter your choice: ")
# print(f"Current list: {computer_parts}")


even = [2, 4, 6, 8]
odd = [1,3, 5, 7, 9]
even.extend(odd)
even.sort()
print(even)
even.sort(reverse=True)
print(even)





