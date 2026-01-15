print("Guess the price and win the prize!")
g = int(input("Enter your guess:"))
c = 44500
x = 1
while g != 44500:
    if g < 44500:
        x = x+1
        print("Too low!")
        g = int(input("Enter your guess:"))
    elif g > 44500:
        x = x+1
        print("Too high!")
        g = int(input("Enter your guess:"))

if x <= 5:
    print("It took",x,"guesses.\nYou won the car!")
else:
    print("It took",x,"guesses.\nToo many guesses!")
    
