# Iterations in Numpy array
import numpy as np
# n= np.array([10,20,30,40,50,60,70,80,90,100]) # creating array with list
# # print (n)
# for i in n:
#     print (i)   

# print (n.dtype)  
#--------------------------------------------------
# num = np.array([[11,22,33], [44,55,66]]) # creating 2 D array with list
# for i in num :
#     print (i)
# print (num.dtype)  
# print (num.ndim)
#------------------------------------------------------
num = np.array([[[11,22,33], [44,55,66]], [[110,220,330], [440,550,660]]]) # creating 2 D array with list
for i in num :
    print ("Each matrix 2D array is :")
    print (i)
print (num.dtype)  
print (num.ndim)