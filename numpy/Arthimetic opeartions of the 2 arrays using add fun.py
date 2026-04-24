# Addition of the 2 arrays using add function
import numpy as np
arr1 = np.array([5,10,15,40])
arr2 = np.array([1,2,3,4])
# resultadd = np.add(arr1,arr2) # adding the 2 arrays using add function
# print ("Result of addition is : ")
# print (resultadd)
resultaddcol = np.add([arr1, arr2], axis = 1) # adding the 2 arrays using add function
print ("Result of addition is : ")
print (resultaddcol)

resultsub = np.subtract(arr1,arr2) # subtracting the 2 arrays using subtract function
print ("Result of subtraction is : ")       
print (resultsub)

resultmul = np.multiply(arr1,arr2) # multiplying the 2 arrays using multiply function
print ("Result of multiplication is : ")    
print (resultmul)

resultdiv = np.divide(arr1,arr2) # dividing the 2 arrays using divide function
print ("Result of division is : ")  
print (resultdiv)

