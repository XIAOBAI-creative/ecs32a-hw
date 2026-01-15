def main():
    # Part 1
    # Build dictionary mapping countries to happiness index
    happy_dict = make_happy_dict()

    # Uncomment the line below to test the make_happy_dict function
    # make_happy_dict()

    # Part 2
    # Print key-value pairs sorted by key
    # Uncomment the function call below for part 2 only
    # print_sorted_dictionary(happy_dict)

    # Part 3
    # Uncomment the function call below for part 3 only
    # lookup happiness by country until the user enters done
    # lookup_happiness_by_country(happy_dict)

    # Part 4
    # Uncomment the function call below for part 4 only
    # Read file containing population and GDP data and add happiness data
    read_gdp_data(happy_dict)

def make_happy_dict():
    happy_dict = {}
    with open('happiness.csv', 'r') as file:
        file.readline()
        for line in file:
            columns = line.strip().split(',')
            country = columns[0]
            happiness_index = columns[2]
            happy_dict[country] = happiness_index
    return happy_dict

def print_sorted_dictionary(D):
    if type(D) != type({}):
        print("Dictionary not found")
        return
    print("Contents of dictionary sorted by key.")
    print("Key", "Value")
    for key in sorted(D.keys()):
        print(key, D[key])

def lookup_happiness_by_country(happy_dict):
    while True:
        country = input("Enter a country to lookup or 'done' to exit:")
        if country.lower() == 'done':
            break

        if country in happy_dict:
            print(happy_dict[country])

def read_gdp_data(happy_dict):
    with open('world_pop_gdp.tsv', 'r') as file:
        header = file.readline().strip()
        print("Country,Population in Millions,GDP per Capita,Happiness") 

        for line in file:
            columns = line.strip().split('\t')
            country = columns[0]
            population = float(columns[1].replace(',', ''))
            gdp_per_capita = float(columns[2].replace('$', '').replace(',', ''))
            
            if country in happy_dict and population >= 100:
                happiness_index = happy_dict[country]
                print(f"{country},{population:.2f},{gdp_per_capita},{happiness_index}")

main()
