text = input("Type anything: ")

reverse = ''

for i in range(len(text)-1, -1, -1):
    reverse+=text[i]

if text.lower() == reverse.lower():
    print("palindrome")
else:
    print("not palindrome")