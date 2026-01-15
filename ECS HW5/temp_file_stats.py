# Homework5 part 2
# Yinan XU
#
# find the minimum and maximum  temperature for all of the years in the file and the years they occured in

#get file name
f = input("Temperature anomaly filename:")
with open(f, 'r') as file:
#read file
    file.readline()
    max_value = None
    min_value = None
    max_year = None
    min_year = None

#go through the file to find what we need
    for line in file:
        line = line.strip()
        year, value = line.split(',')
        value = float(value)

        #two situation
        if min_value is None or value < min_value:
            min_value = value
            min_year = year
        if max_value is None or value > max_value:
            max_value = value
            max_year = year
    print("Min temp:", min_value, "in", min_year)
    print("Max temp:", max_value, "in", max_year)
