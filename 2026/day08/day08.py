import functools


@functools.cache
def sum_upto(nb) -> int:
    return (nb * (nb + 1) // 2) + len(seed)


def gen_password(index):
    while index >= len(seed):
        left, right = 0, 1
        while sum_upto(right) <= index:
            left, right = right, right * 2
        while left + 1 < right:
            mid = ((right - left) // 2) + left
            if sum_upto(mid) <= index:
                left = mid
            else:
                right = mid
        index = left - 1 + sum_upto(right) - index
    return index


test_seed = "abcde"
test_password_start = 60
test_password_length = 8

seed = "bvdhtkmq"
password_start = 1351
password_length = 16

start_add = 100000000000000

ans = ""
for i in range(
    password_start - 1 + start_add,
    password_start + password_length - 1 + start_add
  ):
    ans += seed[gen_password(i)]
print(ans)
