# Homework 3 Problem 1
# Victor Zhang
#
# calculate the coin to dollars
print("Compute your pocket change!")
q = int(input("Quarters?"))# 0.25
d = int(input("Dimes?"))#0.1
n = int(input("Nickels?"))#0.05
p = int(input("Pennies?"))#0.1
m = (q/4 + d/10 + n/20 + p/100)#calculate process
m_str ="${:.2f}".format(m)
print("The total is",m_str)#output
