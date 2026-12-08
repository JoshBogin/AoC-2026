from pathlib import Path
from day_2_part_1 import getInstructionDistance

input_path = Path(__file__).with_name("puzzle_input.txt")
instructions = input_path.read_text(encoding="utf-8")

print(instructions)

waypoints = "roygbv"

optimized_instructions = ""

# this time we need to take the instructions and re-arrange them for efficiency
# rybryb should rearrange to rrbbyy
# always start with r's since it the starting character, then go backward through waypoints from there
# check if each exists and remove them from the program as you go through each
optimal_waypoint_order = "rvbgyo"

# Try looping through optimal char order
# count the number of each in the instructions and add them to a new string in order
for w in optimal_waypoint_order:
    count = instructions.count(w)
    optimized_instructions += w * count

print(f"Optimized Instructions: {optimized_instructions}")

# call distance function from part 1
robot_distance = getInstructionDistance(optimized_instructions)

print(f"Optimized Distance: {robot_distance}")