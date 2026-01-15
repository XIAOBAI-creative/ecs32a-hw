t = float(input("Enter total:"))
p = 15
while p <= 25:
    a = t * (p / 100)
    formatted_a = "${:.2f}".format(a)
    formatted_p = "{:.0f}%".format(p)
    print("A", formatted_p, "tip is", formatted_a)
    p += 1
