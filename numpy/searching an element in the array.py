# searching an element in the array
import numpy as np
num= np.array((10,20,30,50,60,70,30,70,100)) # creating array with tuple
for i in num :
    print (i)
print ("Index of 70 is : ")
print (np.where(num==70)) # searching the index of 70 in the array
