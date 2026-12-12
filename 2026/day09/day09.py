import heapq

test_input = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

with open("input.txt") as file:
    data = file.read()


def load_input(input_data: str):
    return [[[
        cell for cell in line]
        for line in grid.split('\n') if line]
        for grid in input_data.split("\n\n")
    ]


def find_robots(grid) -> list[tuple[y, x]]:
    n, m = len(grid), len(grid[0])
    robots = []

    for y in range(n):
        for x in range(m):
            if grid[y][x] == "@":
                robots.append((y, x))
    return robots


def minstep_shelter(grid, robot_pos: tuple[int, int]) -> int:
    n, m = len(grid), len(grid[0])
    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
    ]

    seen, heap = set(), []
    heapq.heappush(heap, (0, *robot_pos))

    while heap:
        cost, y, x = heapq.heappop(heap)
        for direction in directions:
            new_y, new_x = y + direction[0], x + direction[1]
            if 0 <= new_y < n and 0 <= new_x < m and (new_y, new_x) not in seen:
                seen.add((new_y, new_x))
                if grid[new_y][new_x] == 'S':
                    return cost + 1
                if grid[new_y][new_x] != '#':
                    heapq.heappush(heap, (cost + 1, new_y, new_x))

    raise ValueError("Shelter not Found")


grids = load_input(data)
ans = 1
for grid in grids:
    robots = find_robots(grid)
    ans *= sum(minstep_shelter(grid, robot) for robot in robots)
print(ans)
