# Homework5 part 4
# Yinan XU
#
# get the calculations for year and average

#samw with previous one
f = input("Temperature anomaly filename:")
valuelist = []
with open(f, 'r') as file:
    file.readline()
    for line in file:
        year, value = line.strip().split(',')
        value = float(value)
        valuelist.append(value)
#doing calculation
k = int(input("Enter window size:"))
if 0 <= k <= 60:
    index = k
    year = 1880 + index
    ave = sum(valuelist[index - k:index + k + 1]) / (2 * k + 1)
    print(f"{year},{ave:.4f}")
