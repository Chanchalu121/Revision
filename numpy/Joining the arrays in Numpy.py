# Joining the arrays in Numpy
import numpy as np
arr1= np.array([1,2,3,4,5,6])
arr2= np.array([10,20,30,40,50,60])

print ("Array1 is : ")
for i in arr1:
    print (i)

print ("Array2 is : ")
for i in arr2:
    print (i)

joinofarray = np.concatenate((arr1 , arr2)) # joining the arrays
print ("Joined array is : ")
print (joinofarray)