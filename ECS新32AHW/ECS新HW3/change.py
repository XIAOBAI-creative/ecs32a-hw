# Homework 3 Problem 2
# Victor Zhang
#
# calculate the cents and trans to coin
c = int(input("Enter cents:"))
#ask for cents
print("The minimum coins for",c,"cents are:")
q = int(c/25)#Quarters
d = int((c-q*25)/10)#Dimes
n = int((c-q*25-d*10)/5)#Nickels
p = int(c-q*25-d*10-n*5)#Pennies
print(q,"Quarters")
print(d,"Dimes")
print(n,"Nickels")
print(p,"Pennies")#output
