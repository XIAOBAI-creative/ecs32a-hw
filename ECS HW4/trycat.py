while True:
    try:
        f = input("Enter a file name to open:")
        infile = open(f)
        for line in infile:
            line = line.strip()
            print(line)
        infile.close()
        break
    except FileNotFoundError:
        print("Could not open '" + f + "'")
