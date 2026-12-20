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

lst_between = []
lst_diff = []
d = {}

# model
# b/w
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
    a, b = sorted([a, b])
    lst_between.append({
        "point": point,
        "a": a,
        "b": b,
    })


def add_diff(s: str) -> None:
    a, leftover = s.split(" is ")
    leftover, b = leftover.split(" from ")
    y, x = leftover.split(',')
    y, x = int(y), int(x)
    lst_diff.append({
        "a": a,
        "b": b,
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


def search_data(data: str) -> None:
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


search_data(data)
change = True
while change:
    currnet_size = len(d)
    lst_diff = try_lst_diff(lst_diff)
    lst_between = try_lst_between(lst_between)
    change = len(d) != currnet_size


# between_one_value = [
#     list(ell.values())[:3] for ell in lst_between
# ]


# index = 0
# custom_pt = {}
# for i in range(len(between_one_value)):
#     for j in range(i + 1, len(between_one_value)):
#         if between_one_value[i][0] == between_one_value[j][0]:
#             if between_one_value[i][1] == between_one_value[j][1]:
#                 custom_pt[between_one_value[i][2]] = f"custom_{index}"
#                 custom_pt[between_one_value[j][2]] = f"custom_{index}"
#                 index += 1
#             elif between_one_value[i][2] == between_one_value[j][2]:
#                 custom_pt[between_one_value[i][1]] = f"custom_{index}"
#                 custom_pt[between_one_value[j][1]] = f"custom_{index}"
#                 index += 1
#         elif between_one_value[i][1] == between_one_value[j][1]:
#             if between_one_value[i][2] == between_one_value[j][2]:
#                 custom_pt[between_one_value[i][0]] = f"custom_{index}"
#                 custom_pt[between_one_value[j][0]] = f"custom_{index}"
#                 index += 1


# between_one_value = [
#     ell for ell in between_one_value
#     if any(ell2 in d for ell2 in ell)
# ]


# diff_points = []
# for ell in lst_diff:
#     diff_points.append(list(ell.values())[:2])

# o = []
# for first_ell in between_one_value:
#     x, y, z = first_ell
#     if x in custom_pt: x = custom_pt[x]
#     if y in custom_pt: y = custom_pt[y]
#     if z in custom_pt: z = custom_pt[z]
#     for seconde_ell in diff_points:
#         a, b = seconde_ell
#         if a in custom_pt: a = custom_pt[a]
#         if b in custom_pt: b = custom_pt[b]
#         if a in first_ell and b in first_ell:
#             o.append({
#                 "first_ell": first_ell,
#                 "seconde_ell": seconde_ell
#             })
#             print("yes")

# print(o)
# o empty w/ the current input
