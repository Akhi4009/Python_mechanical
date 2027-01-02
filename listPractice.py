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


items = ["pen", "book", "ruler"]

print(len(items))          # 3
print("book" in items)     # True
print("phone" not in items)  # True

for item in items:
    print(item)

for index, item in enumerate(items):
    print(f"{index}: {item}")

values = [0, 1, 2, 3, 4, 5]

print(values[1:4])  # [1, 2, 3]
print(values[:3])   # [0, 1, 2]
print(values[3:])   # [3, 4, 5]
print(values[::2])  # [0, 2, 4]
print(values[::-1]) # reversed copy

scores = [40, 10, 30, 20]

scores.sort()      # changes the list
print(scores)
scores.sort(reverse=True)     # descending order
print(scores)

new_scores = sorted(scores)   # returns a new sorted list
print(new_scores)
scores.reverse()              # reverses the current order
print(scores)
print(new_scores)

words = ["pear", "fig", "watermelon"]
print(sorted(words, key=len))
print(words)

square = [ number**2 for number in range(10)]
print(square)

even_square = [number**2 for number in range(10) if number%2==0]
odd_square =[number**2 for number in range(10) if number%2!=0]
print(even_square)
print(odd_square)

values = [8, 3, 12, 5]

print(min(values))  # 3
print(max(values))  # 12
print(sum(values))  # 28
print(any(value > 10 for value in values))  # True
print(all(value > 0 for value in values))   # True

point = [4, 9]
x, y = point
print(x, y)

first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)
# first = 1, middle = [2, 3, 4], last = 5

