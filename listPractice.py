current_choice = ""
available_parts = ["CPU", "GPU", "RAM", "Motherboard", "Power Supply"]
computer_parts = []
valid_choices = [str(i) for i in range(1, len(available_parts) + 1)]
# print(valid_choices)
while current_choice != "0":
    if current_choice in valid_choices:
        index = int(current_choice) - 1
        chosen_part = available_parts[index]
        if chosen_part in computer_parts:
            print(f"Removing {current_choice} to the list.")
            computer_parts.remove(chosen_part)
        else:
            print(f"Adding {current_choice} to the list.")
            computer_parts.append(chosen_part)
        print(f"Your list now contains: {computer_parts}")
    else:
        print("Please add options from the list below:")
        for number,part in enumerate(available_parts, start=1):
            print(f"{number}: {part}")
    current_choice = input("Please enter your choice: ")
print(f"Current list: {computer_parts}")


even = [2, 4, 6, 8]
odd = [1,3, 5, 7, 9]
even.extend(odd)
even.sort()
print(even)
even.sort(reverse=True)
print(even)

numbers = [10, 20, 30]
names = ["Asha", "Ravi", "Mina"]
mixed = [7, "hello", True]
empty = []
print(numbers)
print(type(numbers[0]))
print(type(names[0]))
print(type(mixed[0]))
print(type(empty))

colors = ["red", "green", "blue"]

print(colors[0])   # red
print(colors[2])   # blue
print(colors[-1])  # blue
print(colors[-2])  # green

colors[1] = "yellow"       # replace an item
print(colors)
colors.append("purple")    # add one item at the end
print(colors)
colors.insert(1, "green")  # add at a specific index
print(colors)
colors.extend(["black", "white"])  # add several items
print(colors)

colors.remove("yellow")  # remove the first matching value
print(colors)
last = colors.pop()      # remove and return the last item
print(last)
print(colors)
first = colors.pop(0)    # remove and return the item at index 0
print(first)
print(colors)
del colors[0]            # delete by index
print(colors)
colors.clear()           # remove everything
print(colors)


