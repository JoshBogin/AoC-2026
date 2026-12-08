from pathlib import Path

input_path = Path(__file__).with_name("puzzle_input.txt")
instructions = input_path.read_text(encoding="utf-8")

print(instructions)

# maybe start by generating a waypoint string using the number of 
# instructions as the max possible string of characters it could cover
#
# i.e. obbvb has a length of 5 so waypoint string would be roygbv * 5
# waypoints = "roygbv" * len(instructions)
#
# gonna save the above logic for now as it might be unecessary
waypoints = "roygbv"

print(waypoints)

def getInstructionDistance(instructions: str) -> int:
    # Then, need to start from the first r and go to next char in the instructions string
    last_point = "r"
    robot_distance = 0

    for i in instructions:
        # if instruction is same as last point, then need to skip ahead 6 so the next instance of that point
        if last_point == i:
            robot_distance += len(waypoints)
        # else we can just determine distance from last point to next instructions point
        else:
            # Distance Calculation:
            # if curr_index > last_index:
            #   if last = r and curr = b, dist = 4
            #       curr (4) - last (0) = 4
            #
            # if curr_index < last_index:
            #   if last = b and curr = g, dist = 5
            #   len(waypoints) (6) - last_index (4) + curr_index (3) = 5
            #   curr (3) - last (4) = - 1
            # 
            # need to get index of char and check if it's less than the last index
            # if so we're looping back around
            # else curr - last should work
            curr_index = waypoints.index(i)
            last_index = waypoints.index(last_point)
            print(curr_index, last_index)

            if curr_index > last_index:
                robot_distance += curr_index - last_index
            else:
                # Looping around: add distance from end of waypoints to distance to next point
                robot_distance += len(waypoints) - last_index + curr_index

            last_point = i

    return robot_distance

print(getInstructionDistance(instructions))