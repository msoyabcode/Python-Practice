
text = input("Type something: ")

duplicate = ""

for i in text:
    if i not in duplicate:
        duplicate+=i

print(duplicate)
    
        