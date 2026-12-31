

# num = [1, 2, 6, 1, 2, 3, 3, 7 ]


# freq_map = {}

# for i in range(0, len(num)):
#     if num[i] in freq_map:
#         freq_map[num[i]]+=1

#     else:
#         freq_map[num[i]] = 1

# print(freq_map)

# print(freq_map[6])  # if find specific key of any value





num = [1, 2, 6, 1, 2, 3, 3, 7,8,8 ]

hash_map = {}

for i in range(0, len(num)):
    hash_map[num[i]] = hash_map.get(num[i], 0) +1

print(hash_map)

print("it is a sorted dictionary: ", dict(sorted(hash_map.items())))
