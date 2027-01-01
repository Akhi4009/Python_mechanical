current_choice = ""
available_parts = ["CPU", "GPU", "RAM", "Motherboard", "Power Supply"]
computer_parts = []
while current_choice != "0":
    if current_choice in "12345":
        print(f"Adding {current_choice} to the list.")
        if current_choice == "1":
            computer_parts.append("CPU")
        elif current_choice == "2": 
            computer_parts.append("GPU")
        elif current_choice == "3":
            computer_parts.append("RAM")
        elif current_choice == "4": 
            computer_parts.append("Motherboard")
        elif current_choice == "5":
            computer_parts.append("Power Supply")
    else:
        print("Please add options from the list below:")
        for number,part in enumerate(available_parts, start=1):
            print(f"{number}: {part}")
    current_choice = input("Please enter your choice: ")
print(f"Current list: {computer_parts}")

