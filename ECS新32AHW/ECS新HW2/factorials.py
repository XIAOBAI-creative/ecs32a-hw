# factorials.py
# vICTOR zHANG
#
# calculate the factorials
for n in range(10, 0, -1):
    f = 1
    for i in range(1, n + 1):# =each factorial for 1 to 10
        f *= i
        n = str(n)
    print(n+"!:",f)
