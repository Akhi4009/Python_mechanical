current_choice = ""
available_parts = ["CPU", "GPU", "RAM", "Motherboard", "Power Supply"]
computer_parts = []
valid_choices = [str(i) for i in range(1, len(available_parts) + 1)]
# print(valid_choices)
while current_choice != "0":
    if current_choice in valid_choices:
        print(f"Adding {current_choice} to the list.")
        index = int(current_choice) - 1
        computer_parts.append(available_parts[index])
    else:
        print("Please add options from the list below:")
        for number,part in enumerate(available_parts, start=1):
            print(f"{number}: {part}")
    current_choice = input("Please enter your choice: ")
print(f"Current list: {computer_parts}")


