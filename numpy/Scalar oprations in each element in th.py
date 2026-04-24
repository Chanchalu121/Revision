# Scalar oprations in each element in the array
import numpy as np  
n1 = np.array ([5,10,15,20,30]) # creating array with list
n2 = np.array ([20,30,15,80,30]) # creating array   
n3 = np.array ([10,20,30,40,50]) # creating array with list
n4 = np.array ([50,60,70,80,90]) # creating array with list


n1 = n1 +5 # adding 5 to each element in the array
n2 = n2 - 5 # subtracting 5 from each element in the array
print ("Array1 after adding 5 is : ")       
print ("Updated Array1 is : ")
print (n1)
print ("Array2 after subtracting 5 is : ")       
print ("Updated Array2 is : ")
print (n2)
n3 = n3*2 # multiplying each element in the array by 2
n4 = n4/5 # dividing each element in the array by 5
print ("Array3 after multiplying by 2 is : ")   
print ("Updated Array3 is : ")
print (n3)
print ("Array4 after dividing by 5 is : ")  
print ("Updated Array4 is : ")
print (n4)
