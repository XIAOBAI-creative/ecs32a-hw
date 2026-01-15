g = 0
print("ART: Who painted 'The Persistance of Memory'?")
print("a. Dali\nb. Munch\nc. Picasso")
x = (input("Enter your choice:"))
if x =='a':
    print("Correct!")
    g = g+1
else:
    if x == 'b' or x == 'c':
        print("The correct answer was a")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was a")#No. 1
    
print("ENTERTAINMENT: How many oscars did Hitchcock win?")
print("a. None\nb. One\nc. Two")
y = (input("Enter your choice:"))
if y =='a':
    print("Correct!")
    g = g+1
else:
    if y == 'b' or y == 'c':
        print("The correct answer was a")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was a")#No. 2

print("SCIENCE: Which dinosaur is most closely related to the pelican?")
print("a. Velociraptor\nb. Stegosaurus\nc. Pterodactyl")
z = (input("Enter your choice:"))
if z =='a':
    print("Correct!")
    g = g+1
else:
    if z == 'b' or z == 'c':
        print("The correct answer was a")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was a")#No. 3


print("HISTORY: Which of the following was not invented in Baja California?")
print("a. Margaritas\nb. Chocolate\nc. Caesar Salad")
p = (input("Enter your choice:"))
if p =='b':
    print("Correct!")
    g = g+1
else:
    if p == 'a' or p == 'c':
        print("The correct answer was b")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was b")#No. 4

print("SCIENCE AND NATURE: Can pigs swim?")
print("a. Yes\nb. No\nc. Only in salt water")
l = (input("Enter your choice:"))
if l =='a':
    print("Correct!")
    g = g+1
else:
    if l == 'b' or l == 'c':
        print("The correct answer was a")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was a")#No. 5

print("SPORT AND LEISURE: What color is the middle Olympic ring?")
print("a. Red\nb. Blue\nc. Black")
m = (input("Enter your choice:"))
if m =='c':
    print("Correct!")
    g = g+1
else:
    if m == 'b' or m == 'a':
        print("The correct answer was c")
    else:
        print("Invalid input! Enter a, b, or c next time.")
        print("The correct answer was c")#No. 6


print("GENIUS: In ancient Rome, what is L divided by X?")
w = (input("Enter your answer:"))
if w == '5'or w == 'V':
    print("Correct!")
    g = g+1
else:
    print("Correct answers were 5 or V")

print("Your final score is",g)

if g <= 2:
    print("You were unlucky!")
if g > 2 and g<=4:
    print("At least you did better than chance!")
if g > 4 and g<=6:
    print("Excellent!")
if g == 7:
    print("Genius!")



