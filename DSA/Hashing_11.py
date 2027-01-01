
# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# for num in m:
#     count = 0

#     for x in n:        this is simple code 10^8 * 10^8 = 10^16, it mean tle error will come          
#         if x == num:
#             count+=1
#     print(num, "=", count)









# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# hash_list = [0]*11

# for num in n:
#     hash_list[num]+=1

# for i in m:
#     if i<1 or i>10:
#         print(i, "=", 0)
#     else:
#      print(i, "=", hash_list[i])







# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# hash_map = {}

# # Pre-storing
# for num in n:
#     if num in hash_map:
#         hash_map[num] += 1
#     else:
#         hash_map[num] = 1

# # Fetching
# for i in m:
#     if i in hash_map:
#         print(i, "=", hash_map[i])
#     else:
#         print(i, "=", 0)

# print(hash_map)






s = ["a", "s", "d", "g", "z", "x"]

q = ["d", "a", "y", "x"]

hash_list = [0]*26

for i in s:
    ascii_code = ord(i)
    index = ascii_code-97
    hash_list[index]+=1

for j in q:
    ascii_code = ord(j)
    index = ascii_code-97
    print(j, hash_list[index])
