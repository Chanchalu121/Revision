# reshaping from 3d to 1d array
import numpy as np
shape1= np.array([[[11,22,33],[44,55,66]], [[77,88,99],[70,80,90]]]) # creating 3 D array with list
print (shape1)
print (shape1.ndim) # dimension of array
shape2= shape1.reshape(-1) # reshaping 3 D array to 1 D array
print (shape2)
print (shape2.ndim) # dimension of array