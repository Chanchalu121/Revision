# joining the arrays in Numpy using dstack and column_stack functions
import numpy as np
n1 = np.array([1,2,3,4,5]) # creating array
n2 = np.array([6,7,8,9,10]) # creating array
print ("Array1 is : ")
for i in n1 :
    print (i)
print ("Array2 is :")
for i in n2:
    print (i)
resarr = np.dstack ((n1,n2)) # joining the arrays using dstack function
print ("Joined array using dstack is : ")
print (resarr)
resarr1 = np.column_stack((n1,n2)) # joining the arrays using column_stack function
print ("Joined array using column_stack is : ")     
print (resarr1)