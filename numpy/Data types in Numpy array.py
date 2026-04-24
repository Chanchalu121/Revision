# Data types in Numpy array
import numpy as np
a= np.array([2]) # creating array with list
print (type(a)) # data type of array
print (a.dtype) # data type of array
str= np.array(['Maths','science','english']) # creating array with list
print(str.dtype) # data type of array
str2= np.array(['Maths','science','english', 'history'], dtype = 'S10') # creating array with
print (str2.dtype)