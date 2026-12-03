with open("input.txt") as f:
    grid = f.read().splitlines()


rows = len(grid)
cols = len(grid[0])

count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != "#":
            continue

        for d in range(1, min(rows - r, cols - c)):
            if (
                grid[r][c + d] == "#"
                and grid[r + d][c] == "#"
                and grid[r + d][c + d] == "#"
            ):
                count += 1
print(count)
