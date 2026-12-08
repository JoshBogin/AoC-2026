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

# need to figure out how to get the top 3 most common items
# could try to do it in line with the previous loop but lets start with a separate function
# maybe some sort of filter or flatten function

sorted_dict = dict(sorted(num_counts.items(), key=lambda item: item[1]))

print(sorted_dict)

top_3_items = dict(list(sorted_dict.items())[-3:])

print(top_3_items)

# flat map and mutliply item values in dict
product = math.prod(int(number) for number in top_3_items.keys())

print(product)