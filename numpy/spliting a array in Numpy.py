# Spliting a array in Numpy
import numpy as np
a=np.array ([10,20,30,40,50,60,70,80,90,100]) # creating array with list
for i in a:
    print (i)

    splitedarray = np.array_split(a,4) # spliting the array into 3 parts
print ("Splited array is : ")
print (splitedarray)
print ("first array is : ")
print (splitedarray[0])
print ("Third array is :")
print (splitedarray[2])