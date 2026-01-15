#heart.py
# Victor Zhang
#
# calculate the max and min heart rate
a = input("Enter your age:")#store the input
a = int(a)# to be integer
b = float((220-a)*0.5)
c = float((220-a)*0.85)
print("Your maximum heart rate is",220-a,"bpm")
print("Your target heart rate is",b,"-",c,"bpm")#output
