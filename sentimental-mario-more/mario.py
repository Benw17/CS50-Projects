from cs50 import get_int

height = 0
while height < 1 or height > 8:
    height = get_int("Height: ")

counter = 1

for _ in range(height):
    print(" " * (height - 1), end="")
    height -= 1
    print("#" * counter, end="  ")
    print("#" * counter)
    counter += 1
