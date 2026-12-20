test_data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


with open("input.txt") as file:
    data = file.read()

lst_co = []
lst_between = []
lst_diff = []
d = {}


# model
# diff
{
    'point': str,
    "p_a": str,
    "p_b": str,
}

# diff
{
    'point': str,
    'end': str,
    "y": int,
    "x": int,
}


def add_co(s: str) -> None:
    point, co = s.split(" is at ")
    y, x = co.split(",")
    d[point] = (int(y), int(x))


def add_between(s: str) -> None:
    point, leftover = s.split(" is between ")
    a, b = leftover.split(" and ")
    lst_between.append({
        "point": point,
        "a": a,
        "b": b,
    })


def add_diff(s: str) -> None:
    point, leftover = s.split(" is ")
    leftover, end = leftover.split(" from ")
    y, x = leftover.split(',')
    y, x = int(y), int(x)
    lst_diff.append({
        "a": point,
        "b": end,
        "y": y,
        "x": x,
    })


def try_lst_diff(lst_diff) -> list:
    new_lst = []
    while lst_diff:
        ell = lst_diff.pop()
        if ell["a"] in d and ell["b"] in d:
            continue
        elif ell["b"] in d:
            y_placed, x_placed = d[ell["b"]]
            y, x = y_placed + ell["y"], x_placed + ell["x"]
            d[ell["a"]] = (y, x)
        elif ell["a"] in d:
            y_placed, x_placed = d[ell["a"]]
            y, x = y_placed - ell["y"], x_placed - ell["x"]
            d[ell["b"]] = (y, x)
        else:
            new_lst.append(ell)
    return new_lst


def try_lst_between(lst_between) -> list:
    new_lst = []
    while lst_between:
        ell = lst_between.pop()
        if ell["a"] in d and ell["b"] in d and ell["point"] in d:
            continue
        if ell["a"] in d and ell["b"] in d:
            y = (d[ell["a"]][0] + d[ell["b"]][0]) // 2
            x = (d[ell["a"]][1] + d[ell["b"]][1]) // 2
            d[ell["point"]] = (y, x)
        elif ell["point"] in d and (ell["a"] in d or ell["b"] in d):
            pt = "a" if ell["a"] in d else "b"
            y = d[ell["point"]][0]*2 - d[ell[pt]][0]
            x = d[ell["point"]][1]*2 - d[ell[pt]][1]
            d[ell["a" if ell["a"] not in d else "b"]] = (y, x)
        else:
            new_lst.append(ell)
    return new_lst


for line in data.split("\n"):
    ell = line.split(" ")
    if ell[1] != "is":
        raise ValueError("Not excpected")
    if ell[2] == "at":
        add_co(line)
    elif ell[2] == "between":
        add_between(line)
    elif ell[-2] == "from":
        add_diff(line)
    else:
        raise ValueError("Not excpected")

change = True
while change:
    currnet_size = len(d)
    lst_diff = try_lst_diff(lst_diff)
    lst_between = try_lst_between(lst_between)
    change = len(d) != currnet_size


print(
    lst_diff
)

# import json

# with open("data1.json", "w") as file:
#     json.dump(d, file, indent=2)


print(len(d))

# for name in d.keys():
#     d[name] = d[name][0] - 15000, d[name][1] - 15000

# sqr = [[" "] * 70] * 70


# for _, (y, x) in d.items():
#     sqr[y//100][x//100] = "@"

# for line in sqr:
#     print(line)

# from collections import defaultdict
# line_1 = defaultdict(list)
# line_2 = defaultdict(list)

# for name, (y, x) in d.items():
#     line_1[y].append(name)
#     line_2[x].append(name)


# lst = [(co, len(name_lst)) for co, name_lst in line_1.items() if len(name_lst) >= 2]
# lst_2 = [(co, len(name_lst)) for co, name_lst in line_2.items() if len(name_lst) >= 2]
# lst.sort()
# lst_2.sort()

# print(lst)
# print(lst_2)

# for ell in line_1.values():
#     print(ell)
