# num = int(input("Enter number: "))

# factor = []

# for i in range(1, num+1):
#     if num%i == 0:
#         factor.append(i)
        

# print(factor)


# num = int(input("Enter number: "))

# factor = []

# for i in range(1, num//2+1):
#     if num%i == 0:
#         factor.append(i)

# factor.append(num)

# print(factor)





# num = 36

# i  
#    1 --  36
#    2 --  18
#    3 --  12
#    4 --  9
#    6 --  6


from math import sqrt

num = int(input("Enter number: "))

factor = []

for i in range(1, int(sqrt(num)+1)):
    if num%i == 0:
        factor.append(i)

        if num//i != i:
            factor.append(num//i)

factor.sort()           

print(factor)