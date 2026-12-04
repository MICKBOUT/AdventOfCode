from collections import defaultdict
import time

with open("input.txt") as file:
    data = [line for line in file.read().split("\n") if line]


s = "".join(data)


def is_match(s1: str, s2: str) -> bool:
    for i in range(len(s2)):
        if s2[i] != '?' and s2[i] != s1[i]:
            return False
    return True


def gen_permutation(s: str, index: int = 0) -> list[str]:
    available_caracter = "roygbv"
    while index < len(s) and s[index] != '?':
        index += 1
    if index >= len(s):
        return [s]
    else:
        ans = []
        for letter in available_caracter:
            ans += gen_permutation(s[:index] + letter + s[index+1:], index + 1)
        return ans


def find_cost_v1(s) -> int:
    l = len(s)
    for i in range(l):
        sub_w = s[:i+1]
        for test_gen in gen_permutation(sub_w):
            if is_match(test_gen * (l//(i+1)+1), s):
                return i + 1


def find_cost_v2(s) -> int:
    for i in range(1, len(s)):
        d = defaultdict(set)
        for index, letter in enumerate(s):
            if letter == '?':
                continue
            d[index % i].add(letter)
            if len(d[index % i]) > 1:
                break
        else:
            return i
    return len(s)


def find_cost_v3(s) -> int:
    for i in range(1, len(s)):
        if all(
            len({
                s[index]for index in range(j, len(s), i)
                if s[index] != '?'
            }) <= 1
            for j in range(i)
        ):
            return i
    return len(s)


t = time.time()
ans = 0
for ell in data:
    ans += find_cost_v3(ell)
print(ans, time.time() - t, "s")

t = time.time()
ans = find_cost_v3(s)
print(ans, time.time() - t, "s")
