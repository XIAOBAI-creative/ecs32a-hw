# Homework5 part 6
# Yinan XU
#
# Output part 5 as a csv

#previous code
f = input("Temperature anomaly filename:")
valuelist = []
with open(f, 'r') as file:
    file.readline()
    for line in file:
        year, value = line.strip().split(',')
        value = float(value)
        valuelist.append(value)

k = int(input("Enter window size:")) 
#open the csv and get value, then ouput the result
with open('MovingAve.csv', 'w') as output_file:
    output_file.write("Year,Value\n")
    start_year = 1940
    for index in range(k, len(valuelist) - k):
        year = start_year + index - k  #year calculation
        ave = sum(valuelist[index - k:index + k + 1]) / (2 * k + 1)
        output_file.write(f"{year},{ave:.4f}\n")
