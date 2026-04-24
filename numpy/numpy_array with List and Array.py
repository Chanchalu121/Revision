# numpy array with List and Array
import numpy as npp
a= npp.array((20,40,80)) # creating array with tuple
print (a)
#print (a.ndim) # dimension of array
b= npp.array(((5,10,15),(20,50,45))) # creating array with tuple
print (b)
print (b.ndim) # dimension of array
print ("Size of array is :",b.shape)# shape of array
print ("Size of array is :",b.size) # size of array