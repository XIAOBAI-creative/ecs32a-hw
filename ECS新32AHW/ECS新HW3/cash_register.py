# Homework 3 Problem 4
# Victor Zhang
#
# calculate the items and total price
p = 0.0
c = 0
#initial variables
print("Cash register (press enter to exit)")
while True:#while loop, stop when no input
    i = input("Enter item cost:")    
    if i == "":
        break
    i = float(i)
    p += i#add each price
    c += 1#plus one for each time
c = int(c)
if int(c) > 0:#depends on different situation to give output
    formatted_total = "${:.2f}".format(p)
    print(f"You entered",c,"items totaling",formatted_total)
else:
    print("You entered 0 items totaling $0.00")
