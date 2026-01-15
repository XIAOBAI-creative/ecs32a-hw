# Homework 3 Problem 7a
# Victor Zhang
#
# estimate the pi
import math
#use math
n = int(input("Number of terms:"))
#ask for input
pi = 0.0
for k in range(n):#for loop for pi
    pi += (-1)**k / (2*k + 1)
pi *= 4
error = -(pi - math.pi)#calculate error
print("Estimate of pi:", format(pi, '.9f'))
print("Error:", format(error, '.9f'))#outputs
