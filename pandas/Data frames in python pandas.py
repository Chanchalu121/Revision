# Data frames in python pandas
import pandas as pd
data = {
    'Name' : ['Ramesh', 'Suresh', 'Naresh', 'Mahesh'],
    'Age' : [25,22,24,26],
    'Salary' : [50000, 60000, 55000, 65000],
    'City' : ['Delhi', 'Mumbai', 'Bangalore', 'Chennai']
}

df = pd.DataFrame (data)
# print (df)
# print (type(df))
print (df.head(2)) # first 2 rows
print (df.tail (2)) # last 2 rows
# print (df.columns) # column names
# print (df.dtypes) # data types of columns
df.rename (columns = {'Name' : 'Employee Name','Salary' : 'Emp_Salary'}, inplace= True) # renaming columns)
print (df)
print (df.info()) # information about the DataFrame
print ("Detailed Description of DataFrame is ") 
print (df.describe()) # detailed description of DataFrame