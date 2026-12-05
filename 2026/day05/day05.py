import time
import functools
import sys

sys.setrecursionlimit(10000)

def value(start: int, button: int) -> int:
	return start * 10 + button

def mult(start: int, button: int) -> int:
	return start * button

def div(start: int, button: int) -> int:
	return start // button

def repl(start: int, v1: str, v2: str) -> int:
	s = str(start)
	new_s = ""
	for letter in s:
		new_s += v2 if letter == v1 else letter
	return int(new_s) 


def octa(start: int) -> int:
	ans = int(oct(start)[2:])
	
	return ans

def bskp(start: int) -> int:
	return start // 10

# [/3] [*9] [9] [*7] [bksp] [oct] [0->3] [1->9] [7]
available_fn = [
	functools.partial(div, functools.Placeholder, 3),
	functools.partial(mult, functools.Placeholder, 9),
	functools.partial(value, functools.Placeholder, 9),
	functools.partial(mult, functools.Placeholder, 7),
	bskp,
	octa,
	functools.partial(repl, functools.Placeholder, "0", "3"),
	functools.partial(repl, functools.Placeholder, "1", "9"),
	functools.partial(value, functools.Placeholder, 7)
]

available_fn_test = [
	functools.partial(value, functools.Placeholder, 9),
	functools.partial(mult, functools.Placeholder, 9),
	functools.partial(div, functools.Placeholder, 2),
	functools.partial(repl, functools.Placeholder, "1", "9"),
	octa,
	bskp,
]

def recu(value: int = 0, turn_left = 3, ans: set = set()) -> set:
	if turn_left > 0:
		for fn in available_fn:
			new_ell = fn(value)
			ans.add(new_ell)
			recu(new_ell, turn_left - 1)
	return ans

t = time.time()
print(sum(recu()), f"{time.time() - t:.6f}s")

seen = set()
def recu_2(value: int = 0):
	for fn in available_fn:
		new_ell = fn(value)
		if new_ell > 9999 or new_ell in seen:
			continue
		seen.add(new_ell)
		recu_2(new_ell)

t = time.time()
print(sum(recu()), f"{time.time() - t:.6f}s")
