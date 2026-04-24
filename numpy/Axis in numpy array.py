# Axis in numpy array
import numpy as np
arr1 = np.array([[1,2,30,48,5],[11,22,33,44,78],[111,222,333,444,555]]) # creating 2 D array with list
print (arr1)
print (np.min(arr1)) # minimum element in the array
print (np.max(arr1)) # maximum element in the array
print ("Minimum element along axis 0 is : ")
print (np.min(arr1, axis = 0)) # minimum element along axis 0
print ("Minimum element along axis 1 is : ")
print (np.min(arr1, axis = 1)) # maximum element along axis 0