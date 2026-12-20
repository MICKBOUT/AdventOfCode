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


with open("input.txt") as file:
    data = file.read()


def manadge_op(line) -> tuple:
    if "if" in line:
        return manadge_if(line)
    return manadge_base(line)


def manadge_if(line) -> tuple[int, int, bool, int]:
    base_line, cond = line.split(" if ")
    sign, nb = manadge_base(base_line)
    bigger = ">" in cond
    _, nb_cond = cond.rsplit(" ", maxsplit=1)
    nb_cond = int(nb_cond)
    return sign, nb, bigger, nb_cond


# sign de acc, nb a ajouter
# tuple[-1 | 1, int]
def manadge_base(line) -> tuple[int, int]:
    line = line[6:]
    sign = " + " if " + " in line else " - "
    p1, p2 = line.split(sign)
    if "acc" in p2:
        if sign == " - ":
            p2 = "-" + p2
            sign = " + "
        p1, p2 = p2, p1
    sign = -1 if p1[0] == "-" else 1
    return sign, int(p2)


def execute_ops(raw_ops, nb):
    acc = nb
    for op in raw_ops:
        op = op[6:]
        if "if" in op:
            op += " else acc"
        acc = eval(op)
    return acc


raw_ops = [line for line in data.split("\n") if line]
ops = [manadge_op(line) for line in raw_ops]


targets = {2026}
for index, op in enumerate(reversed(ops)):
    print(f"{index}/{len(ops)} {len(targets)} ({index*100/len(ops):f}%)")

    if len(op) == 2:
        sign, nb = op
        targets = {sign * (target - nb) for target in targets}
    else:  # len(op) == 4
        sign, nb, bigger, nb_cond = op
        new_targets = set()
        for target in targets:
            previous = sign * (target - nb)
            previous_matches = previous > nb_cond if bigger else previous < nb_cond
            target_matches = target > nb_cond if bigger else target < nb_cond
            if previous_matches:
                new_targets.add(previous)
            if not target_matches:
                new_targets.add(target)
        targets = new_targets

print(targets)
print(len(targets))
# print([execute_ops(raw_ops, target) for target in targets])
