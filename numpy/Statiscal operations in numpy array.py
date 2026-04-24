# Statiscal operations in numpy array
import numpy as np
n1 = np.array([10,20,200,40,50]) # creating array with list
n2= np.array ([5,10,105,20,25]) # creating array with list
# meann1 = np.mean (n1) # mean of the array     
# print ("Mean of the array1 is : ")
# print (meann1)

# meann2 = np.mean (n2) # mean of the array
# print ("Mean of the array2 is : ")
# print (meann2)

median1 = np.median (n1) # median of the array
print ("Median of the array1 is : ")
print (median1)

median2 = np.median (n2) # median of the array
print ("Median of the array2 is : ")    
print (median2)

stddev1 = np.std(n1) # standard deviation of the array
print ("Standard deviation of the array1 is : ")    
print (stddev1)

stddev2 = np.std(n2) # standard deviation of the array
print ("Standard deviation of the array2 is : ")    
print (stddev2)