text = input("Type something: ")

reverse = ""

for i in range(len(text)-1, -1, -1 ):
    reverse = reverse + text[i]

print(reverse)



# text = input("Type something: ")

# # reverse = ""

# # reverse = reverse+text[::-1]
# print(text[::-1])