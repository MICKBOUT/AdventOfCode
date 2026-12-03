import time

with open("input.txt") as file:
    data = file.read()


def count_sqrt(data) -> int:
    grid = [
        [cell == '#' for cell in row]
        for row in data.split("\n")
        if row
    ]
    lst = set()
    n, m, ans = len(grid), len(grid[0]), 0
    for row in range(n):
        for col in range(m):
            if not grid[row][col]:
                continue
            for height in range(n - row):
                for side in range(1, m - col):
                    if col + side - height < 0 or col - height < 0:
                        break
                    try:
                        if (
                            grid[row + height][col + side] and
                            grid[row + height + side][col + side - height] and
                            grid[row + side][col - height]
                        ):
                            ans += 1
                    except IndexError:
                        continue
    print(len(lst))
    return ans


t = time.time()
print(count_sqrt(data))
print(f"{time.time() - t:.3}s")
