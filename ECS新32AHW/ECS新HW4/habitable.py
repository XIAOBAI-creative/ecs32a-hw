# Homework 4 Problem 3
# Victor Zhang
#
# find closest Potentially Habitable Planet

import math#for sqrt
# Calculate inner and outer edges for habitable zone
def calculate_habitable_zone(luminosity):
    inner_edge = math.sqrt(luminosity / 1.1)
    outer_edge = math.sqrt(luminosity / 0.53)#the function that provided
    return inner_edge, outer_edge
    pass

#creat list, check planetary system, Calculate habitable zone, check if is in habitable zone
def find_habitable_planets(names, distances, luminosities):
    habitable_names = []
    habitable_distances = []  
    for i in range(len(names)):# check each planetary system
        inner_edge, outer_edge = calculate_habitable_zone(luminosities[i])# use calculate habitable zone function for the current star
        if inner_edge <= distances[i] <= outer_edge:# Check if the planet is in habitable zone
            habitable_names.append(names[i])
            habitable_distances.append(distances[i])
    return habitable_names, habitable_distances
    pass

# Find index of closest habitable planet
def find_closest_habitable_planet(habitable_planets, distances):
    closest_index = distances.index(min(distances))#min distances
    closest_planet = habitable_planets[closest_index]
    return closest_planet
    pass

# find the planets
def main():
    planet_names = ["Kepler-22b", "Kepler-69c", "Kepler-442b", "Kepler-62f", "Kepler-186f"]
    
    # Distances in astronomical units (AU)
    planet_distances = [0.85, 0.64, 1.1, 0.72, 0.38]

    # Luminosities relative to the Sun 
    star_luminosities = [0.8, 0.7, 0.6, 0.4, 0.05]    
    
    # Calculate habitable zones and find habitable planets
    habitable_planets, habitable_distances = find_habitable_planets(planet_names, planet_distances, star_luminosities)
    print("Potentially Habitable Planets:", habitable_planets)
    
    # Further analysis to find the closest habitable planet
    closest_planet = find_closest_habitable_planet(habitable_planets, habitable_distances)
    print("Closest Potentially Habitable Planet:", closest_planet)

if __name__ == "__main__":
    main()
