# triangular.py
# vICTOR zHANG
#
# calculate the triangular
n = 10
triangular = 0
for i in range(1, n + 1): #range from 1 to 10
    triangular = triangular + i
print("Triangular number", n, "via loop:", triangular)
print("Triangular number", n, "via formula:", str(n * (n + 1) // 2) + ".0")#output
