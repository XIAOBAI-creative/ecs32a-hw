# Homework 3 Problem 6
# Victor Zhang
#
#calculates gas milage
tm = 0
tg = 0
e = False#assign the base variables
print("Your Personal Fuel Economy")
while not e:#while loop
    m = input("Number of miles traveled (or enter to exit):")
    if m == "":
        e = True
        #enter to exit
    else:
        g = input("Number of gallons needed:")#second input
        if g == "":
            print("Invalid input. Please enter numeric values for miles and gallons.")
            continue#continue to ask
        
        miles = float(m)
        gallons = float(g)#change it to float to make sure it can work in follow code
        
        if gallons > 0:
            mileage_this_tank = miles / gallons
            tm += miles
            tg += gallons#calculate miles, gas, and milage
            print(f"Mileage this tank = {mileage_this_tank:.1f}")

if tg != 0:  #if not equal to zero
    average_mileage = tm / tg  # Calculate average mileage
    print(f"Average mileage = {average_mileage:.1f}")

