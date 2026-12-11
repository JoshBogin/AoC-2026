from pathlib import Path
from day_2_part_1 import getInstructionDistance

input_path = Path(__file__).with_name("puzzle_input.txt")
instructions = input_path.read_text(encoding="utf-8").splitlines()

print(instructions)

# Should start by storing all tree's in a dictionary for easy lookup

# Then will need to think in vectors between coordinate pairs to match square patterns
