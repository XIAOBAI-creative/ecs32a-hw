# Homework5 part 3
# Yinan XU
#
#compute a moving average to observe the long term trend in the data.

#get file
f = input("Temperature anomaly filename:")
valuelist = []
with open(f, 'r')as file:
    #similar with previous one
    file.readline()
    for line in file:
        year, value = line.strip().split(',')
        value = float(value)
        valuelist.append(value)
print(valuelist)
