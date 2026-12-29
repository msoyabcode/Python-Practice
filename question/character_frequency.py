text = input("Type something: ")

counting = {}

for i in text:
    if i in counting:
        counting[i] = counting[i]+1

    else:
        counting[i]= 1

print(counting)