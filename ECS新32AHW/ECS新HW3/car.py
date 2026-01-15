# Homework 3 Problem 5
# Victor Zhang
#
# let people guess a number
print("Guess the price and win the prize!")
g = int(input("Enter your guess:"))
#ask for input
c = 44500
x = 1
while g != 44500:#what happens when incorrect
    if g < 44500:
        x = x+1
        print("Too low!")#when lower
        g = int(input("Enter your guess:"))
    elif g > 44500:
        x = x+1
        print("Too high!")#when higher
        g = int(input("Enter your guess:"))

if x <= 5:#depends on time to give a result
    print("It took",x,"guesses.\nYou won the car!")
else:
    print("It took",x,"guesses.\nToo many guesses!")
    
