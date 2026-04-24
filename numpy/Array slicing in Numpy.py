# Attay slicing in Numpy
import numpy as np
# a= np.array([10,20,30,40,50,60,70,80,90,100]) # creating array with list
# print (a)
# print (a[0:3]) # 0th to 2nd index
# print (a[1:4]) # 1st to 3rd index
# print (a[2:]) # 0th to 5th index with step size of 2
# print (a[0:5:2]) # 0th to 4th index with step size of 2
# print (a[0:10:3]) # 0th to 9th index with step size of 3    
b= np.array(((1,2,3,4,5),(11,22,33,44,55))) # creating 2 D array with tuple
# print (b)
print (b[0:3, 0:1]) # 0th to 2nd row and 0th to 4th column