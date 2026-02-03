import pyodbc
import json
from datetime import date, time
from decimal import Decimal

# Define a custom JSON encoder to handle date, time, and Decimal objects
class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (date, time)):
            return obj.isoformat()
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)

# Define the connection parameters
# Using a raw string (r'') to avoid backslash escape issues
server = 'JANGRA\\MSSQLSERVER01'
database = 'MLPL'

# Use Windows Authentication (Trusted_Connection=yes)
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'

# Establish a connection
connection = pyodbc.connect(connection_string)

# Create a cursor
cursor = connection.cursor()

# Execute a SQL query
cursor.execute('SELECT * FROM CL_CustomerBill_Header')
rows = cursor.fetchall()

# Define a list to store the data
data_list = []

# Convert data to a list of dictionaries
for row in rows:
    data_dict = {}
    for i in range(len(cursor.description)):
        column_name = cursor.description[i][0]
        column_value = row[i]
        data_dict[column_name] = column_value
    data_list.append(data_dict)

# Close the cursor and connection
cursor.close()
connection.close()

# Convert data to JSON using the custom CustomEncoder
json_data = json.dumps(data_list, indent=4, cls=CustomEncoder)

# Print the JSON data
print(json_data)

file_path = 'output.json'

with open(file_path, 'w') as json_file:
    json_file.write(json_data)

print(f"Json data has been saved to : {file_path}")