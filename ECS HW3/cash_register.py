p = 0.0
c = 0
print("Cash register (press enter to exit)")
while True:
    i = input("Enter item cost:")    
    if i == "":
        break
    i = float(i)
    p += i
    c += 1
c = int(c)
if int(c) > 0:
    formatted_total = "${:.2f}".format(p)
    print(f"You entered",c,"items totaling",formatted_total)
else:
    print("You entered 0 items totaling $0.00")
