with open("input.txt") as f:
    grid = f.read().splitlines()

rows = len(grid)
cols = len(grid[0])

count = 0
trees = set()
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            trees.add((c, r))

for a in trees:
    for b in trees:
        if a == b:
            continue

        dx = b[0] - a[0]
        dy = b[1] - a[1]

        u = (-dy, dx)

        d = (a[0] + u[0], a[1] + u[1])
        c = (b[0] + u[0], b[1] + u[1])

        if c in trees and d in trees:
            count += 1

print(count / 4)
