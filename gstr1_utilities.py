import pandas as pd

# Create a dataframe
data = {'Column1':[1,2,3,4], 'Column2':['A', 'B', 'C','D']}

df = pd.DataFrame(data)

# Write an excel file
df.to_excel('new_data.xlsx', index=False)

# Read data from excel
df = pd.read_excel('new_data.xlsx')
print(df)

# Update data in the dataFrame
df.loc[df['Column1'] == 2, 'Column2'] = 'X'

# Write the dataFrame to excel
df.to_excel('updated_data.xlsx', index=False)
df1 = pd.read_excel('updated_data.xlsx')
print(df1)

# Delete rows where column1 is 2
df = df[df['Column1'] != 2]

# Write the filter dataFrame to excel
df.to_excel('')