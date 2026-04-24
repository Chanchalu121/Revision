# Sorting a arrays in Numpy
import numpy as np
# arrint = np.array ([10,20,50,35,12,90,45]) # creating array with list
# for i in arrint :
#     print (i)
# print ("Sorted array is : ")
# sort = np.sort(arrint) # sorting the array integers
# print (sort)
# ------------------------------------------------------------------
# arrchar =np.array (['banana', 'apple', 'orange','watermelon', 'grapes']) # creating array with list
# for i in arrchar :
#     print (i)
# print ("Sorted array is : ")
# sort = np.sort(arrchar) # sorting the array characters
# print (sort)
# ----------------------------------------------------------------------

n = np.array ([[11,52,33,44,55], [66,11,88,100,98]]) # creating 2 D array with list
for i in n :
    print (i)   
print ("Sorted array is : ")
sort = np.sort(n) # sorting the 2 D array
print (sort)