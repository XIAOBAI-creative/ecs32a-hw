# paint.py
# Victor Zhang
#
# calculate the cans that we need to use to paint the room
print("Paint coverage estimator")#output
c = float(input("Length of room in inches:"))
k = float(input("Width of room in inches:"))
g = float(input("Average height of room in inches:"))#variable
a = int((c+k)*2*g/14400)+1 #function
print("You'll want",a,"cans.")
