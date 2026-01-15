tm = 0
tg = 0

e = False
print("Your Personal Fuel Economy")
while not e:
    m = input("Number of miles traveled (or enter to exit):")
    
    if m == "":
        e = True
    else:
        g = input("Number of gallons needed:")
        
        if g == "":
            print("Invalid input. Please enter numeric values for miles and gallons.")
            continue
        
        miles = float(m)
        gallons = float(g)
        
        if gallons > 0:
            mileage_this_tank = miles / gallons
            tm += miles
            tg += gallons
            print(f"Mileage this tank = {mileage_this_tank:.1f}")


if tg != 0:
    average_mileage = tm / tg
    print(f"Average mileage = {average_mileage:.1f}")


