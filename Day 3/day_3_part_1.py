from pathlib import Path

input_path = Path(__file__).with_name("puzzle_input.txt")
forest_grid = input_path.read_text(encoding="utf-8").splitlines()
print(forest_grid)

# Valid pathes must exact squares
# So you can loop to each point and check from that point to the end of the row
# and search at (i, j), (i + x, j), (i, j + x), and (i + x, j + x) to see if they
# are all trees

# I think the above loop approach can work, but I need to utilize some soft of
# window to make it so it's only checking points where squares could be
# so r1 = 0 and r2 = 1, then only check at c = 0 and c = 1 for a square.
# If r1 = 5 and r2 = 25, then check at 

tree_squares = 0

n = len(forest_grid)
m = len(forest_grid[0])

print(n, m)

# loop through all rows
for r1 in range(0, n):
    for r2 in range(r1+1, n):
        # get diff between rows to use to set columns to search for squares only
        diff = r2 - r1

        # loop through all columns
        for c1 in range(0, m):
            # only search for pairs that match distance between rows
            c2 = c1 + diff

            # exit loop if c2 reaches bound
            if c2 >= m: continue

            # check that all corners are #s for a valid square and iterate count if so
            if (forest_grid[r1][c1] == '#' and forest_grid[r1][c2] == '#' and forest_grid[r2][c1] == '#' and forest_grid[r2][c2] == '#'):
                tree_squares += 1
                print(f"({r1}, {c1}), ({r1}, {c2}), ({r2}, {c1}), ({r2}, {c2}),")
                print(forest_grid[r1][c1], forest_grid[r1][c2], forest_grid[r2][c1], forest_grid[r2][c2])

print(tree_squares)