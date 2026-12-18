data = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

# acc = acc + 48 if acc < 460

# data = """
# acc = acc + 50 if acc < 2000
# """

# 2026 = start + 100 if start > 2000
# 2026 > 2000 -> 2026 + 100 = 2126
# 1926 < 2000 -> 
# 

# """


with open("input.txt") as file:
    data = file.read()

ops = [line for line in data.split("\n") if line]

clean_op = []
for op in ops:
    _, op = op.split(" = ")
    if '>' in op or '<' in op:
        op += " else acc"
    op = op.replace("+ -", "- ")
    clean_op.append(op)


# print("\n".join(clean_op))

def _sub_part(op, target):
    sign = ' - ' if ' - ' in op else ' + '
    p1, p2 = op.split(sign)
    if p1 == "acc":
        target = {eval(str(ell) + "-" + sign + p2) for ell in target}
    else:  # p2 == acc
        target = {eval(f"({ell}{sign}{p1})*-1") for ell in target}
    return target


def find_candadats(clean_op):
    target = {2026}
    for index, op in enumerate(reversed(clean_op)):
        print(f"{index}/{len(clean_op)}")
        print(len(target))
        if not('>' in op or '<' in op):
            target = _sub_part(op, target)
        else:
            opperation, cond = op.split("if")
            cond, else_part = cond.split("else")
            sign = ' - ' if ' - ' in opperation else ' + '
            p1, p2 = opperation.split(sign)
            new_target = set()
            for index, ell in enumerate(target):
                if p1 == "acc":
                    tmp = eval(str(ell) + "-" + sign + p2)
                    current_cond = cond.replace("acc", str(tmp))
                    if eval(current_cond):
                        new_target |= _sub_part(opperation, [ell])
                    cond_v2 = cond.replace("acc", str(ell))
                    if not eval(cond_v2):
                        new_target.add(ell)
                else:
                    tmp = eval(f"({ell}{sign}{p1})*-1")
                    current_cond = cond.replace("acc", str(tmp))
                    if eval(current_cond):
                        new_target |= _sub_part(opperation, [ell])
                    cond_v2 = cond.replace("acc", str(ell))
                    if not eval(cond_v2):
                        new_target.add(ell)
            target = new_target
    return target

def calculate(clean_op, start_value):
    acc = start_value
    for op in clean_op:
        op =  op.replace("acc", str(acc))
        acc = eval(op)
    return acc

a = find_candadats(clean_op)
print(a)
print(len(a))
# for ell in a:
#     if calculate(clean_op, ell) != 2026:
#         print("nope")

# print(op)
