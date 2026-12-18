import copy

data = """
...#..
......
F...F.
L..7..
......
...#..
"""

data = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""

with open("input.txt") as file:
    data = file.read()


pieces_set = {"|", "-", "F", "7", "L", "J"}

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

print_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


def corresponding_dir(directions: list[str]):
    for key, value in dir_table.items():
        if value == directions:
            return key
    raise ValueError("???")


def can_connect(cell, direction_from) -> bool:
    return inverted_direction[direction_from] in dir_table[cell]

def need_connect(cell, direction_from) -> bool:
    return inverted_direction[direction_from] in dir_table[cell]

def lst_available_direction(grid, y, x) -> tuple[set, set]:
    can, forced = set(), set()
    if x > 0 and can_connect(grid[y][x - 1], "left"):
        can.add("left")
        if grid[y][x - 1] != '.':
            forced.add("left")
    if x < len(grid[0]) - 1 and can_connect(grid[y][x + 1], "right"):
        can.add("right")
        if grid[y][x + 1] != '.':
            forced.add("right")
    if y > 0 and can_connect(grid[y - 1][x], "up"):
        can.add("up")
        if grid[y - 1][x] != '.':
            forced.add("up")
    if y < len(grid) - 1 and can_connect(grid[y + 1][x], "down"):
        can.add("down")
        if grid[y + 1][x] != '.':
            forced.add("down")
    return can, forced

def solve_grid(grid):
    n, m = len(grid), len(grid[0])
    change = True
    while change:
        change = False
        for y in range(n):
            for x in range(m):
                if grid[y][x] != ".":
                    continue
                can, forced = lst_available_direction(grid, y, x)
                if len(forced) > 2 or len(can) < 2:
                    raise ValueError("gird not possible")
                if len(forced) == 2:
                    grid[y][x] = corresponding_dir(forced)
                    change = True
                elif len(can) == 2:
                    grid[y][x] = corresponding_dir(can)
                    change = True
    return grid


def count_print_time(grid: list[list[str]]) -> int:
    ans = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] in ['.', '#']:
                continue
            mult = 1 + col*1000 + row
            ans += mult * print_time[grid[row][col]]
    return ans


def possible_pice(can, forced):
    possible = set()
    for piece in pieces_set:
        if forced & dir_table[piece] == forced and len(can & dir_table[piece]) >= 2:
            possible.add(piece)
    if not possible:
        raise ValueError("nothing possible")
    return possible


def is_full(grid):
    return all(cell != '.' for line in grid for cell in line)


def is_valide(grid) -> bool:
    "WARNING THIS DOSN'T WORK IF THE FIRST CELL IS # BUT I DON'T CARE"
    cell_count = 0
    y, x = 0, 1
    direction = "right"
    seen = set()

    while (y, x) not in seen:
        seen.add((y, x))
        cell_count += 1
        direction = list(
            dir_table[grid[y][x]] - {inverted_direction[direction]}
        )[0]
        if direction == "left":
            x -= 1
        if direction == "right":
            x += 1
        if direction == "up":
            y -= 1
        if direction == "down":
            y += 1
    return cell_count == sum(1 for line in grid for cell in line if cell not in ['.', '#'])


def backtraking(grid: list[list[str]]):
    grid = solve_grid(grid)
    for line in range(len(grid)):
        for row in range(len(grid[0])):
            if grid[line][row] != ".":
                continue
            can, forced = lst_available_direction(grid, line, row)
            possible = possible_pice(can, forced)
            for piece in possible:
                grid[line][row] = piece
                try:
                    # return backtraking(copy.deepcopy(grid))
                    g = backtraking(copy.deepcopy(grid))
                    if is_full(g):
                        return g
                except ValueError:
                    grid[line][row] = '.'
    if not is_valide(grid):
        raise ValueError("not valide")
    return grid


grid = [[cell for cell in line] for line in data.split("\n") if line]

# print(
#     is_valide(grid)
# )

grid = backtraking(grid)
for line in grid:
    print("".join(line))
print(count_print_time(grid))