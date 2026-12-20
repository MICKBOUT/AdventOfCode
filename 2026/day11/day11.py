import heapq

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

# data = """
# acc = 1538 - acc
# acc = acc + 513
# acc = 3937 - acc
# acc = acc + -359
# """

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


def find_intervals(ops):
    targets = [(2026, 2026)]
    for index, op in enumerate(reversed(ops)):
        print(f"{index}/{len(ops)} {len(targets)} ({index*100/len(ops):f}%)")
        new_targets = []
        for target in targets:
            low, high = target
            if len(op) == 2:
                sign, nb = op
                if sign == 1:
                    low = low - nb
                    high = high - nb
                else:
                    low, high = (high - nb) * sign, (low - nb) * sign
                heapq.heappush(new_targets, (low, high))

            else:  # len(op) == 4
                sign, nb, bigger, nb_cond = op
                previous_a, previous_b = sign * (low - nb), sign * (high - nb)
                previous_low = min(previous_a, previous_b)
                previous_high = max(previous_a, previous_b)
                if bigger:
                    matching_low = max(previous_low, nb_cond + 1)
                    if matching_low <= previous_high:
                        heapq.heappush(
                            new_targets, (matching_low, previous_high))
                    unchanged_high = min(high, nb_cond)
                    if low <= unchanged_high:
                        heapq.heappush(new_targets, (low, unchanged_high))

                else:
                    matching_high = min(previous_high, nb_cond - 1)
                    if previous_low <= matching_high:
                        heapq.heappush(
                            new_targets, (previous_low, matching_high))
                    unchanged_low = max(low, nb_cond)
                    if unchanged_low <= high:
                        heapq.heappush(new_targets, (unchanged_low, high))

        heapq.heapify(new_targets)
        merged_targets = []
        while new_targets:
            low, high = heapq.heappop(new_targets)
            if merged_targets and low <= merged_targets[-1][1] + 1:
                previous_low, previous_high = merged_targets[-1]
                merged_targets[-1] = (previous_low, max(previous_high, high))
            else:
                heapq.heappush(merged_targets, (low, high))

        targets = merged_targets
    return targets


targets_ranges = find_intervals(ops)
print(
    sum(high - low + 1 for low, high in targets_ranges)
)
# print([execute_ops(raw_ops, 499) for target in targets])
