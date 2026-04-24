# Read and wite data in pandas
import pandas as pd 
data = {
    'Name' : ['Ramesh', 'Suresh', 'Naresh', 'Mahesh'],
    'Age' : [25,22,24,26],
    'Salary' : [50000, 60000, 55000, 65000],
    'City' : ['Delhi', 'Mumbai', 'Bangalore', 'Chennai'],
    'Emp_id' :[101,102,103,104]
}

df = pd.DataFrame (data)
# print (df)
#df.to_csv('employee.csv', index = False) # writing DataFrame to csv file
# df.to_excel('employee_table.xlsx', index=False) # writing DataFrame to excel file
# df.to_json ('employee.json', orient = 'records') # writing DataFrame to json file
# load_csvfile = pd.read_csv('emplyee.csv') # reading csv file to DataFrame
# load_csvfile = pd.read_csv('employee.csv') 
# print (load_csvfile)
# print (df[['Name', 'City']]) # selecting specific columns
print ("Loc values are :")
print (df.loc [0:2]) # selecting specific rows
print ("Iloc values are :")
print (df.iloc [0:2]) # selecting specific rows
print (df[(df.Age > 24) & (df.City == 'Delhi')]) # selecting specific rows based on condition
print (df.where (df['Age'] > 24, other = 'Not Applicable')) # selecting specific rows based on condition 
# print (df.loc [(df.Name == 'Naresh') & (df.Salary >= 55000)]) # selecting specific column