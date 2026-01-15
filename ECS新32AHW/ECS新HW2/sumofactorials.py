# sumoffactorials.py
# vICTOR zHANG
#
# calculate the sum of factorial
n = 10
x = 1
for i in range(1, n + 1):
    f = 1
    for j in range(1, i + 1):
        f *= j
    x += 1 / f # add them togethor

print(x)#output
