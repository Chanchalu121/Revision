# Reshaping of the array in Numpy
import numpy as np
shape1= np.array([11,22,33,44,55,66]) # creating array with list
print (shape1)
print (shape1.ndim) # dimension of array

reshape1= shape1.reshape(2,3) # reshaping 1 D array to 2 D array
print (reshape1)
print (reshape1.ndim) # dimension of array