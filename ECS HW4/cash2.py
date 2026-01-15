print("Automated cash register")
f = input("Enter file of prices:")
infile = open(f, 'r')
total = 0.0
count = 0
for line in infile:
    line = line.strip()
    if line[0:1] == "$":
        line = line[1:]
    try:
        price = float(line)
        total += price
        count += 1
    except ValueError:
        continue
print(f"File contained {count} items totaling ${total:.2f}")
