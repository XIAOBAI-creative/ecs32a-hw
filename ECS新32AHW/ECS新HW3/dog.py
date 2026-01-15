# Homework 3 Problem 3
# Victor Zhang
#
# give a instruction depends on weather and temp
w = input("Enter weather condition (rainy/sunny/snowy/cloudy):")#ask for input, depends on different weather to give a result
if w == "rainy":
    print("Instructions for the walk:\nThe dog should be taken for a short walk with an umbrella.")
if w == "snowy":
    print("Instructions for the walk:\nTake the dog for a short walk and ensure they stay warm.")
if w == "cloudy":
    print("Instructions for the walk:\nEnjoy a regular walk with your dog.")
if w != "cloudy" and w != "snowy" and w != "sunny" and w != "rainy":#if give a invaild answear
    print("Instructions for the walk:\nInvalid weather condition.")
while w == "sunny":#when it is sunny, ask for the temp
    x = int(input("Enter temperature:"))
    if  x > 80 and x <= 114:#each temps
        print("Instructions for the walk:\nThe dog should be taken for a walk in the shade and given water.")
        break
    if  x > 45 and x <= 80:
        print("Instructions for the walk:\nThe dog can enjoy a regular walk.")
        break
    if  x >= -14 and x <= 45:
        print("Instructions for the walk:\nDress the dog warmly for a walk.")
        break
    else:
            print("Instructions for the walk:\nInvalid weather condition.")#when enter a invaild tempa
            break

