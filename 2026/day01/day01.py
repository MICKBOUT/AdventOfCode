from collections import Counter

with open("input.txt") as file:
    row = [int(line) for line in file.read().split("\n") if line]

part_1 = 1
c = Counter(row)
for ell in c.most_common(3):
    value, _ = ell
    part_1 *= value
print(part_1)

part_2 = 1
least_common = c.most_common()[-3:]
for ell in least_common:
    value, _ = ell
    part_2 *= value
print(part_2)
