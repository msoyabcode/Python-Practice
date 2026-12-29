# num = int(input("Enter number "))
# sum = num
# total = 0

# while sum>0:
#     total = total+1
#     sum = sum//10

# print(total)






# reverse number

# num = int(input("Enter number: "))

# n = num
# reverse = 0

# while n>0:
#     ld = n%10
#     reverse = (reverse*10)+ld
#     n = n//10

# if num == reverse:
#     print("p")

# else:
#     print("n p")

# print(reverse)










# Armstrong 153 = 1^3 + 5^3 + 3^3 = 153

num = int(input('Enter numbers: '))

s = len(str(num))

n = num

total = 0

while n>0:
    ld = n%10
    total = total+ (ld**s)
    n = n//10

if total == num:
    print("Armstrong")
else:
    print("Not Armstrong")
    