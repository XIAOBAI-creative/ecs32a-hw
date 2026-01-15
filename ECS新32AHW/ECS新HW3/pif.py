# Homework 3 Problem 7b
# Victor Zhang
#
# estimate the pi
import math#import math
def compute_term(sign, numerator, denominator):
    return sign * numerator / denominator#function
n = int(input("Number of terms:"))#ask for input
pi = 0.0
for k in range(n):#for loop
    term = compute_term((-1)**k, 1, (2*k + 1))#call to function
    pi += term#plus each time
pi *= 4
error = -(pi - math.pi)
print("Estimate of pi:", format(pi, '.9f'))
print("Error:", format(error, '.9f'))#outputs
