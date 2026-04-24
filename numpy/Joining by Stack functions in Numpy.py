# Joining by Stack functions in Numpy
import numpy as np
arr1 = np.array ([1,2,3,4,5])
arr2 = np.array ([6,7,8,9,10])
print ("Array1 is : ")
for i in arr1:
    print (i)
print ("Array2 is : ")
for i in arr2:
    print (i)

resarr = np.stack((arr1,arr2))
resarr1 = np.stack((arr1,arr2), axis =1) # stacking the arrays with axis 1
print ("Stacked array is : ")
print (resarr)
print ("Stacked array with axis 1 is : ")
print (resarr1)