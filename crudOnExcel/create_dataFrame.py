import pandas as pd

# Create dataFrame
data = {'Column1':[1, 2, 3, 4, 5], 'Column2':['A', 'B', 'C', 'D', 'E']}
df = pd.DataFrame(data)

# Write to an excel file
df.to_excel('new_data.xlsx', index=False)

#   Import read_dataFrame.py module
import read_dataFrame
# read data from excel
x = read_dataFrame.read
print(x)