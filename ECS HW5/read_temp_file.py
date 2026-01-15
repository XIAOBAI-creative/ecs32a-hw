# Homework5 part 1
# Yinan XU
#
# get a file name from the user and open it for reading.

#get file name
f = input("Temperature anomaly filename:")
with open(f, 'r')as file:
    #read
    file.readline()
    #go thourgh each line
    for line in file:
        year, value = line.strip().split(',')
        value = float(value)
        print(f"{year} {value}")
