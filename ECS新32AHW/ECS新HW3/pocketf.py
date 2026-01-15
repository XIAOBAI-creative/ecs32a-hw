# Homework 3 Problem 1b
# Victor Zhang
#
# calculate the coin to dollars
def pennies(q, d, n, p):
    return q * 25 + d * 10 + n * 5 + p#define the function
def dollars(p):#define the second funciotn
    return p / 100
print("Compute your pocket change!")
q = int(input("Quarters?"))# 0.25
d = int(input("Dimes?"))#0.1
n = int(input("Nickels?"))#0.05
p = int(input("Pennies?"))#0.1
total_pennies = pennies(q, d, n, p)#use the function
total_dollars = dollars(total_pennies)
total_str = "${:.2f}".format(total_dollars)
print("The total is", total_str)#output
