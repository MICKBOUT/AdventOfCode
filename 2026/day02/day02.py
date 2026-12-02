from collections import Counter


WAYPOINTS = "roygbvroygbv"


def dst_pt(p1: str, p2: str) -> int:
    pos = WAYPOINTS.index(p1)
    des = WAYPOINTS.index(p2, pos + 1)
    return des - pos


def count_travel(s: str) -> int:
    ans, current = 0, 'r'
    for letter in s:
        ans += dst_pt(current, letter)
        current = letter
    return ans


def max_dst(s: str):
    count = Counter(s)
    ans, current = 0, 'r'
    while count:
        maxi, next_letter = 0, None
        for key in count:
            tmp_dst = dst_pt(current, key)
            if tmp_dst > maxi:
                maxi = tmp_dst
                next_letter = key

        ans += maxi
        current = next_letter
        count[next_letter] -= 1
        if count[next_letter] == 0:
            count.pop(next_letter)

    return ans


with open("input.txt") as file:
    text = file.read()

print(count_travel(text))
print(max_dst(text))
