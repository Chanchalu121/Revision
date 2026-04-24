# random bumber generator
from numpy import random
x = random.randint(10) # random integer from 0 to 10
print (x)

y = random.randint (25, size = (3)) # random integer from 0 to 25 with size of 5
print (y)

z = random.choice ([10,20,30,40,50,60,70,80,90,100]) # random element from the array
print ("Random number form choice is :")
print (z)