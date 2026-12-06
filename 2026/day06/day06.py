test = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
data = test

with open("input.txt") as file:
	data = file.read()

data = [line for line in data.split("\n") if line]

from collections import defaultdict

d = defaultdict(list)

for line in data:
	key, val_lst = line.split('-')
	val_lst = [ell for ell in val_lst.split(',')]
	for ell in val_lst:
		d[key].append(ell)
		d[ell].append(key)

def find_corner(d: dict):
	return [key for key, val in d.items() if len(val) == 2]

next_wave = find_corner(d)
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

print(next_wave)