# strring = input("type something: ")

# vowels = 0

# consonents = 0

# for i in strring:
#     if i.lower()=="a" or i.lower()=="e" or i.lower()=="i" or i.lower()=="o" or i.lower()=="u":
#         vowels+=1

#     elif i.isalpha():
#         consonents+=1

# print(f"vowels {vowels} \nconsonents: {consonents}") 

text = input("Type something: ")

vowels = 0
consonants = 0

for i in text.lower():
    if i in "aeiou":
        vowels+=1

    elif i.isalpha():
        consonants+=1


print(f"Vowels {vowels} \nConsonants: {consonants}") 

