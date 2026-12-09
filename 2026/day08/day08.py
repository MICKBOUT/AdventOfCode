seed = "abcde"
password_start = 500
password_length = 8

# seed = "bvdhtkmq"
# password_start= 1351 + 100000000000000
# password_length= 16


ans = seed

i = 0
while len(ans) < password_start + password_length:
    print(len(ans)/password_start)
    ans += ans[i:i+i+1:][::-1]
    i += 1

# print(ans)
# print("abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc")
print(ans)
print(ans[password_start-1:password_start-1+password_length])
