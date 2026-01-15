# Homework 4 Problem 1
# Victor Zhang
#
# convert C list to F list

# Convert Celsius to Fahrenheit with the formula
def convert_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32#function
    return fahrenheit
    pass

# Convert temperature in list
def convert_list(celsius_list):
    fahrenheit_list = []#create list
    for celsius in celsius_list:
        fahrenheit = convert_to_fahrenheit(celsius)
        fahrenheit_list.append(fahrenheit)#list
    return fahrenheit_list
    pass

#main part
def main():
    # ask temperatures
    print("Enter temperatures in Celsius (hit return to end):")
    # ask the input in Celsius until return
    celsius_list = []
    while True:
        temperature_input = input()
        if temperature_input == '':
            break
        celsius = float(temperature_input)
        celsius_list.append(celsius)#list
    fahrenheit_list = convert_list(celsius_list)# Convert list of Celsius to Fahrenheit
    # Print the original list and the converted list
    print("Original temperatures in Celsius:", celsius_list)
    print("Converted temperatures in Fahrenheit:", fahrenheit_list)
if __name__ == "__main__":
    main()
