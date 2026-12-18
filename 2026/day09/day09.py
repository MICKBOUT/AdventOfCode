import heapq
import functools
import time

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


def load_input(input_data: str) -> list[list[list[str]]]:
    return [[[
        cell for cell in line]
        for line in grid.split('\n') if line]
        for grid in input_data.split("\n\n")
    ]


def find_robots(grid: list[list[str]]) -> list[tuple[int, int]]:
    n, m = len(grid), len(grid[0])
    robots = []

    for y in range(n):
        for x in range(m):
            if grid[y][x] == "@":
                robots.append((y, x))
    return robots


def minstep_shelter(grid: list[list[str]], robot: tuple[int, int]) -> int:
    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
    ]
    seen, heap = set(robot), []
    heapq.heappush(heap, (0, *robot))

    while heap:
        cost, y, x = heapq.heappop(heap)
        for direction in directions:
            new_y, new_x = y + direction[0], x + direction[1]
            if (new_y, new_x) not in seen:
                seen.add((new_y, new_x))
                if grid[new_y][new_x] == 'S':
                    return cost + 1
                if grid[new_y][new_x] != '#':
                    heapq.heappush(heap, (cost + 1, new_y, new_x))
    raise ValueError("Shelter not Found")


def find_shelters(grid, robots) -> list:
    def where_shelter(grid: list[list[str]], robot: tuple[int, int]) -> int:
        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1),
        ]
        seen, heap = set(robot), []
        heapq.heappush(heap, (0, *robot))

        while heap:
            cost, y, x = heapq.heappop(heap)
            for direction in directions:
                new_y, new_x = y + direction[0], x + direction[1]
                if (new_y, new_x) not in seen:
                    seen.add((new_y, new_x))
                    if grid[new_y][new_x] == 'S':
                        return new_y, new_x
                    if grid[new_y][new_x] != '#':
                        heapq.heappush(heap, (cost + 1, new_y, new_x))
        raise ValueError("Shelter not Found")
    return [where_shelter(grid, robot) for robot in robots]


def can_go(grid, y, x):
    return grid[y][x] != '#'


def farthest(robots, shelters):
    def _dst(robot, shelter):
        rbt_y, rbt_x = robot
        shltr_y, shltr_x = shelter
        return abs(shltr_y - rbt_y) + abs(shltr_x - rbt_x)
    mini = float("inf")
    for i in range(len(robots)):
        current_dst = _dst(robots[i], shelters[i])
        if mini > current_dst:
            mini = current_dst
    return mini


def minstep_shelter_broadcast(
        grid: list[list[str]],
        robots: tuple[int, int],
        shelters: tuple[int, int]
  ) -> int:
    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
    ]
    seen, heap = set(), []
    seen.add(tuple(robots))
    heapq.heappush(heap, (
        farthest(robots, shelters), robots)
    )

    while heap:
        cost, current_robots = heapq.heappop(heap)
        dst = farthest(current_robots, shelters)
        true_cost = cost - dst
        for direction in directions:
            new_current_robots = []
            for y, x in current_robots:
                new_y, new_x = y, x
                if can_go(grid, y + direction[0], x + direction[1]):
                    new_y, new_x = y + direction[0], x + direction[1]
                new_current_robots.append((new_y, new_x))
            if tuple(new_current_robots) in seen:
                continue
            seen.add(tuple(new_current_robots))
            if all(
                grid[y][x] == 'S' for y, x in new_current_robots
              ):
                return cost + 1
            heapq.heappush(heap, (true_cost + farthest(new_current_robots, shelters) + 1, new_current_robots))
    raise ValueError("Shelter not Found")


t = time.time()
ans = 1
for grid in load_input(test_input):
    robots = find_robots(grid)
    shelters = find_shelters(grid, robots)
    ans *= minstep_shelter_broadcast(grid, robots, shelters)

print(time.time() - t)
print(ans)
