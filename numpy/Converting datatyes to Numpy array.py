# COnverting datatyes to Numpy array
import numpy as np  
num1= np.array([4,1,8,7,6,45])
print(num1)
print (num1.dtype)
num2= num1.astype('int32') # converting data type to int32
print (num2)
print (num2.dtype)
num3= num1.astype('float64') # converting data type to float64
print (num3)
print (num3.dtype)
str = num1.astype('str') # converting data type to string
print (str)
print (str.dtype) 