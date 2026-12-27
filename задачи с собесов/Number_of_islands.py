def islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    count = 0

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != "1" or (i, j) in seen:
                continue

            count += 1
            stack = [(i, j)]
            seen.add((i, j))

            while stack:
                x, y = stack.pop()

                for a, b in [(x-1, y), (x+1, y),
                             (x, y-1), (x, y+1)]:

                    if 0 <= a < rows and 0 <= b < cols:
                        if grid[a][b] == "1" and (a, b) not in seen:
                            seen.add((a, b))
                            stack.append((a, b))

    return count


grid = [
    "11000",
    "11000",
    "00100",
    "00011"
]

print(islands(grid))