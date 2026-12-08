from pathlib import Path
import math

input_path = Path(__file__).with_name("puzzle_input.txt")
lines = input_path.read_text(encoding="utf-8").splitlines()

num_counts = {}

for line in lines:
    if line in num_counts:
        num_counts[line] += 1
    else:
        num_counts[line] = 1

print(num_counts)

# get the 3 least common items
# sort the dict by value counts
sorted_dict = dict(sorted(num_counts.items(), key=lambda item: item[1]))

print(sorted_dict)

# Then, take the first 3 items
fewest_3_items = dict(list(sorted_dict.items())[:3])

print(fewest_3_items)

# multiply the keys of the least common items in shed and print
product = math.prod(int(number) for number in fewest_3_items.keys())

print(product)