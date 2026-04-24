# joining the array using Hstack and Vstack functions in Numpy
import numpy as np  
arr1 = np.array([1,2,3,4,5]) # creating array with list
arr2 = np.array([6,7,8,9,10]) # creating array with list
print ("Array1 is : ")  
for i in arr1:
    print (i)
print ("Array2 is : ")
for i in arr2:
    print (i)

resarr = np.hstack((arr1,arr2)) # joining the arrays using Hstack function
print ("Joined array using Hstack is : ")
print (resarr)
resarr1 = np.vstack((arr1,arr2)) # joining the arrays using Vstack function
print ("Joined array using Vstack is : ")      
print (resarr1)