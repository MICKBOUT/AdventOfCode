from collections import defaultdict


test = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

with open("input.txt") as file:
    data = file.read()

data = [line for line in data.split("\n") if line]
d = defaultdict(list)

for line in data:
    key, val_lst = line.split('-')
    val_lst = [ell for ell in val_lst.split(',')]
    for ell in val_lst:
        d[key].append(ell)
        d[ell].append(key)


def find_corner(d: dict):
    return [key for key, val in d.items() if len(val) == 2]


def not_seen(node) -> str:
    for n in d[node]:
        if n in seen:
            continue
        return n
    return None


def neigbour(node, neigbour):
    for n in d[node]:
        if n in seen:
            continue
        if neigbour in d[n]:
            return n
    return None


corner = find_corner(d)
next_wave = corner[::]
seen = set(next_wave)
while len(next_wave) > 1:
    next_wave, heap = [], next_wave
    while heap:
        node = heap.pop()
        for val in d[node]:
            if val in seen:
                continue
            next_wave.append(val)
            seen.add(val)

top_left = corner[0]
next_node = d[top_left][0]

matrix = [[top_left, next_node]]
seen = set(matrix[0])

while len(d[next_node]) == 3:
    node = next_node
    for test_node in d[node]:
        if test_node in seen:
            continue
        if len(d[test_node]) <= 3:
            next_node = test_node
            seen.add(next_node)
            matrix[0].append(next_node)
            break
    else:
        break

index = 1
while not_seen(matrix[index - 1][0]):

    left_node = not_seen(matrix[index - 1][0])
    seen.add(left_node)

    next_node = neigbour(left_node, matrix[index - 1][1])
    seen.add(next_node)

    matrix.append([left_node, next_node])

    j = 2
    while len(d[next_node]) == 4:
        node = next_node
        next_node = neigbour(node, matrix[index - 1][j])
        seen.add(next_node)
        matrix[index].append(next_node)
        j += 1
    index += 1

matrix[-1].append(not_seen(matrix[-1][-1]))

# for line in matrix:
#     print(line)


def find_ell(node):
    for y in range(len(matrix)):
        for x in range(len(matrix[0])):
            if matrix[y][x] == node:
                return y, x
    raise ValueError('Node not foud')


print(find_ell('2026'))

# 1: 47,30
# 2: 29,59
# 3: 56,35

# y += 20
# x += 26
