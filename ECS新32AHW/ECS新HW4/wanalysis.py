# Homework 4 Problem 2
# Victor Zhang
#
# print and calculate the weather data

# print the weather data
def print_weather_data(data):
    for day in data:
        print("Day:", day[0] + ",", "Temperature:", str(day[1])+"\u00B0C, Wind Speed:", day[2], "km/h, Precipitation:", day[3], "mm")
    pass

# calculate average temperature
def calculate_average_temperature(data):
    total_temperature = sum([day[1] for day in data])#sum
    average_temperature = total_temperature / len(data)#divid
    return round(average_temperature, 6)
    pass

# find max temperature
def find_max_temperature(data):
    max_temp_day = max(data, key=lambda x: x[1])#find max
    return max_temp_day[0]
    pass

# find min temperature
def find_min_temperature(data):
    min_temp_day = min(data, key=lambda x: x[1])#find min
    return min_temp_day[0]
    pass

# Calculate total precipitation
def calculate_total_precipitation(data):
    total_precipitation = sum([day[3] for day in data])
    return round(total_precipitation, 1)#round
    pass

# Find windiest day
def find_windiest_day(data):
    windiest_day = max(data, key=lambda x: x[2])#find max
    return windiest_day[0]
    pass

# Optional bonus functions
# calculate average wind speed for week
def calculate_average_wind_speed(data):
    total_wind_speed = sum([day[2] for day in data])
    average_wind_speed = total_wind_speed / len(data)#sum and divid
    return round(average_wind_speed, 6)#round to 6 digital
    pass

# list all precipitation
def list_days_with_precipitation(data):
    rainy_days = [(day[0], day[3]) for day in data if day[3] > 0]
    return rainy_days
    pass

def main():
    weather_data = [
        ["Monday", 22, 10, 0.0],
        ["Tuesday", 24, 7, 0.2],
        ["Wednesday", 18, 5, 0.0],
        ["Thursday", 21, 4, 0.0],
        ["Friday", 25, 3, 0.1],
        ["Saturday", 24, 5, 0.0],
        ["Sunday", 22, 6, 0.0],
    ]

    # Example function call
    print_weather_data(weather_data)
    # Add your function calls below
    #print all
    print("Average Temperature:", round(calculate_average_temperature(weather_data),2), "\u00B0C")
    print("Max Temperature Day:", find_max_temperature(weather_data))
    print("Min Temperature Day:", find_min_temperature(weather_data))
    print("Total Precipitation:", "{:.2f}".format(calculate_total_precipitation(weather_data)), "mm")
    print("Windiest Day:", find_windiest_day(weather_data))
if __name__ == "__main__":
    main()
