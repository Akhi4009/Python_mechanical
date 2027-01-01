def calc_area(length, width):
    return length * width
print(calc_area(5, 10))

def calc_perimeter(length, width):
    return 2 * (length + width)
print(calc_perimeter(5, 10))

def calc_volume(length, width, height):
    return length * width * height
print(calc_volume(5, 10, 2))

def calc_density(mass, volume):
    return mass / volume
print(calc_density(50, 10))

def calc_roundbar_weight(diameter, length=6, density=7850):
    radius = diameter / 2
    volume = 3.14159 * (radius ** 2) * length
    return volume * density
print(round(calc_roundbar_weight(.020, 6, 7850), 2))

def calc_squarebar_weight(side_length, length=6, density=7850):
    volume = side_length ** 2 * length
    return volume * density
print(round(calc_squarebar_weight(.020, 4, 7850), 2))

def calc_hexbar_weight(side_length, length=6, density=7850):
    volume = (3 * (3 ** 0.5) / 2) * (side_length ** 2) * length
    return volume * density
print(round(calc_hexbar_weight(.020, 4, 7850), 2))

def calc_angle_weight(thickness, width, length=6, density=7850):
    volume = (thickness *2* width * length) - ((thickness ** 2) * length)
    return volume * density
print(round(calc_angle_weight(.005, .050, 6, 7850), 2))

def calc_flatbar_weight(thickness, width, length=6, density=7850):
    volume = thickness * width * length
    return volume * density
print(round(calc_flatbar_weight(.005, .050, 6, 7850), 2))

bar_weight = calc_roundbar_weight(.020, 6, 7850)

def number_of_bars(total_weight=1000, bar_weight=bar_weight):
    return total_weight / bar_weight
print(round(number_of_bars(1000, bar_weight), 2))
from random import random

i = 0
while i < 10:
    print("i is now {}".format(i))
    i+=1
print("#"*80)
for i in range(10):
    print("i is now {}".format(i))

available_exit = ["north", "south", "east", "west"]
chosen_exit = ""
while chosen_exit not in available_exit:
    chosen_exit = input("Please enter your choice: ")
    if chosen_exit.casefold() == "quit":
        print("Game over")
        break
print("are not you glad you got out of there")
import random

answer = random.randint(1,10)
print(answer)
guess = 0
while guess != answer:
    guess = int(input("Guess the number"))
    if guess == 0:break
    if guess == answer:
        print("Correct")
        break
    else:
        if guess < answer:
            print("Too low")
        else:
            print("Too high")

# Binary Search

low = 1
high = 1000
print("Please think of a number between {} and {}".format(low,high))
input("Press enter to start")
gusses = 1
while low!=high:
    guess = low + ( high-low)//2
    high_low = input(" My guess is {}. Should I guess higher or lower? "
                     "Enter h or l, or c if my answer is correct "
                     .format(guess)).casefold()
    if high_low == "h":
        low = guess + 1
    elif high_low == "l":
        high = guess - 1
    elif high_low == "c":
        print("I got it in {} gusses!".format(gusses))
        break
    else:
        print("Please enter h or l or c")
        continue
    gusses += 1
else:
    print("Your number is {}".format(low))
    print("I got it in {} gusses!".format(gusses))




