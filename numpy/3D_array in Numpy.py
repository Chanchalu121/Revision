# 3 D array in Numpy
import numpy as np
a= np.array([[[11,22,33],[1,2,3]],[[44,55,66],[4,5,6]],[[77,88,99],[7,8,9]]]) # creating 3 D array

# print (a)
# print(a[2,0,2]) # 2nd row and 2nd column and 2nd depth
# print(a[2,0,1]) # 2nd row and 2nd column and 2nd depth
print (a[-1]) # last row of array
print (a[-1,-1]) # last row and last column of array
print (a[-1,-1,-1]) # last row and last column and last depth