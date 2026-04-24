# Adding columns to DataFrame

from calendar import month

import pandas as pd
data = {
    'Name' : ['Ramesh', 'Suresh', 'Naresh', 'Mahesh'],
    'Age' : [25,22,24,26],
    'Salary' : [50000, 60000, 55000, 65000],
    'City' : ['Delhi', 'Mumbai', 'Jaipur', 'Chennai']
    }

df = pd.DataFrame (data)
print (df)
df ['Department'] = ['IT','HR','Finance','Sales']
print (df)
df ['Bonus'] = df ['Salary'] * 0.2
print (df)
print (df.__len__()) # number of rows in DataFrame
print (df.__len__()) # number of columns in DataFrame
df.loc [len(df)] = ['Rohit', 27, 70000, 'Pune', 'Marketing', 14000] # adding new row to DataFrame
print (df)
print (df.__len__()) # number of columns in DataFrame
df.loc [1, ['Salary', 'Age']] = [70000, 30] # updating specific cell value in DataFrame

# print (df)
# df.loc[df.Name =='Naresh', 'City']= 'Patna' # updating specific cell value in DataFrame based on condition
#print (df)
# df.drop(df[df.Name == 'Mahesh'].index, inplace=True) # deleting specific row from DataFrame based on condition
# print (df)
# sorting = df.sort_values ('Salary', ascending = False, inplace = True) # sorting DataFrame based on Salary column
# print (sorting)
df ['DOJ'] = ['2020-01-15', '2019-05-20', '2021-03-10', '2018-11-25', '2022-07-01'] # adding new column to DataFrame
print (df)
df['DOJ'] = pd.to_datetime(df['DOJ']) # converting DOJ column to datetime format
# print (type (df['DOJ']))
# print (df['DOJ'].dtype)
yr = df['DOJ'].dt.year # extracting year from DOJ column
mon = df['DOJ'].dt.month # extracting month from DOJ column
dt = df['DOJ'].dt.day # extracting day from DOJ column
day_name = df['DOJ'].dt.day_name()
# print (mon)
# print (dt)    
print (day_name)
res = df['DOJ'] + pd.Timedelta (days =15) # adding 15 days to DOJ column
print (res)
