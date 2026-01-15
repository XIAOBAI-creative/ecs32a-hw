# Homework5 part 5
# Yinan XU
#
#calculate and print the year and the moving average
f = input("Temperature anomaly filename:")
valuelist = []
with open(f, 'r') as file:
    file.readline()
    for line in file:
        year, value = line.strip().split(',')
        value = float(value)
        valuelist.append(value)
k = int(input("Enter window size:"))
#doing calculation
for index in range(k, len(valuelist) - k):
    year = 1880 + index
#average
    ave = sum(valuelist[index - k:index + k + 1]) / (2 * k + 1)
    print(f"{year},{ave:.4f}")
