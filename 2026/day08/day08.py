seed = "12345"
password_start = 500
password_length = 8

# seed = "bvdhtkmq"
# password_start= 1351 + 100000000000000
# password_length= 16

a = 5
add = 1
while a < 100000000000000:
    a += add
    add += 1
    print(a)
    print(a/100000000000000)

# ans = seed

# i = 0
# while len(ans) < password_start + password_length:
#     ans += ans[i:i+i+1:][::-1]
#     i += 1
#     print(len(ans))

# # print(ans)
# # print("abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc")
# for letter in ans:
#     print(letter if letter == "1" else "_", end="")
# print("\n")
# for letter in ans:
#     print(letter if letter == "2" else "_", end="")
# print("\n")
# for letter in ans:
#     print(letter if letter == "3" else "_", end="")
# print("\n")
# for letter in ans:
#     print(letter if letter == "4" else "_", end="")
# print("\n")
# for letter in ans:
#     print(letter if letter == "5" else "_", end="")


# print(ans)
# print(ans[password_start-1:password_start-1+password_length])
