# intersection of the arrays
import numpy as np
num1 = np.array ([5,10,15,20,30])
num2 = np.array ([20,30,15,80,30])
print ("Array1 is : ")

res = np.intersect1d (num1,num2) # intersection of the arrays
print ("Intersection of the arrays is : ")  
print (res)
print ("Difference between 2 arrays is : ")
diff = np.setdiff1d(num1,num2) # difference between 2 arrays
print (diff)