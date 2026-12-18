data = """
...#..
......
F...F.
L..7..
......
...#..
"""

grid = [[cell for cell in line] for line in data.split("\n") if line]


dir_table = {
    "#": set(),
    ".": {"up", "down", "left", "right"},
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"}
}


direction = [
    "up", "right", "down", "left"
]
inverted_direction = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left",
}


def corresponding_dir(directions: list[str]):
    for key, value in dir_table.items():
        if value == directions:
            return key
    raise ValueError("???")


def can_connect(cell, direction_from) -> bool:
    return inverted_direction[direction_from] in dir_table[cell]


def lst_available_direction(grid, y, x):
    ans = set()
    if x > 0 and can_connect(grid[y][x - 1], "left"):
        ans.add("left")
    if x < len(grid[0]) - 1 and can_connect(grid[y][x + 1], "right"):
        ans.add("right")
    if y > 0 and can_connect(grid[y - 1][x], "up"):
        ans.add("up")
    if y < len(grid) - 1 and can_connect(grid[y + 1][x], "down"):
        ans.add("down")
    return ans


for line in grid:
    print(line)

n, m = len(grid), len(grid[0])
change = True
while change:
    print("here")
    change = False
    for y in range(n):
        for x in range(m):
            if grid[y][x] != ".":
                continue
            directions = lst_available_direction(grid, y, x)
            if len(directions) == 2:
                grid[y][x] = corresponding_dir(directions)
                change = True

for line in grid:
    print(line)