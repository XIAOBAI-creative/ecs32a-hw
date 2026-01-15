x = input("Enter a word:")
x = x.lower()
v= ["a", "e", "i", "o", "u"]
for l in x:
    if x[0] not in v:
        l = x[1:] + x[0] + "ay"
        print(x, "in Pig latin is", l)
        break
for z in x:
    if x[0] in v:
        z = x + "way"
        print(x, "in Pig latin is", z)
        break
        
