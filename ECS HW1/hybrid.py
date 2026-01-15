# hybird.py
# Victor Zhang
#
# calculate the fees about car
c = float(input("Cost of car:"))
m = float(input("Miles driven per year:"))
g = float(input("Cost of gas:"))
f = float(input("Fuel efficiency (mpg):"))
e = float(input("Estimated resale value after 5 years:"))#variables
gc = float(m/f*g*5)
cc = float(c-e)
tc = float(gc+cc)#variables
print("Five year gas cost:",gc)
print("Five year car cost:",cc)
print("Five year total cost:",tc)#output
