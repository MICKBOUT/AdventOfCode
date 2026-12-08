

test_data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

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
        'point': point,
        'end': end,
        "y": y,
        "x": x,
    })


for line in test_data.split("\n"):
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

while lst_between or lst_diff:
    new_lst = []
    
    while lst_diff:
        for ell in lst_diff:
            if ell
        if 

print(
    d,
    lst_between,
    lst_diff
)
