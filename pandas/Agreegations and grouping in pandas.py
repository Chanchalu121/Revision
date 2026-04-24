# Agreegations and grouping in pandas
import pandas as pd
data = {
    'Name' : ['Ramesh', 'Suresh', 'Naresh', 'Mahesh'],
    'Age' : [25,22,24,26],
    'Salary' : [50000, 60000, 55000, 65000],
    'City' : ['Delhi', 'Mumbai', 'Jaipur', 'Chennai']
    }

df = pd.DataFrame (data)
print (df)
df['Department'] = ['IT','HR','Finance','Sales','HR2'] # adding new column to DataFrame
print (df)