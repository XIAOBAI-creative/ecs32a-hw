# approx.py
# vICTOR zHANG
#
# calculaate the approx
a = float(input("Enter a number:"))
b = float(input("Enter a number:"))
if a == b: #using if and else to solve different situations
    print("Those numbers are identical")
x = abs(a - b)
if x < 0.01 and x > 0.001:
    print("Those numbers are the same to 2 decimal places")
else:
    if x < 0.001 and x > 0.0001:
        print("Those numbers are the same to 3 decimal places")
    else:
        if x < 0.0001 and x > 0.00001:
            print("Those numbers are the same to 4 decimal places")
        else:
            if x < 0.00001 and x > 0.000001:
                print("Those numbers are the same to 5 decimal places")
            else:
                if x < 0.000001 and x > 0.0000001:
                    print("Those numbers are the same to 6 decimal places")
                else:
                    if x < 0.0000001 and x > 0.00000001:
                        print("Those numbers are the same to 7 decimal places")
                    else:
                        if x < 0.00000001 and x > 0.000000001:
                            print("Those numbers are the same to 8 decimal places")
                        else:
                            if x < 0.000000001 and x > 0.0000000001:
                                print("Those numbers are the same to 9 decimal places")
                            else:
                                if x < 0.0000000001 and x > 0:
                                    print("Those numbers are very nearly identical")
                                else:
                                     if a != b:
                                        print("Those numbers are different")
