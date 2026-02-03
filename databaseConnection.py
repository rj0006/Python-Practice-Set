# pip install pyodbc

import pyodbc
import json
from datetime import date

# Define a custom JSON encoder to handle date objects
class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, date):
            return obj.isoformat()
        return super().default(obj)

# Define the connection parameters
server = 'JANGRA\\MSSQLSERVER01'
database = 'MLPL'

# Use Windows Authentication (Trusted_Connection=yes)
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'

# Establish a connection
connection = pyodbc.connect(connection_string)

# Create a cursor
cursor = connection.cursor()

# Execute a SQL query
cursor.execute("select * from CL_CustomerBill_Header")
rows = cursor.fetchall()

# print in console/terminal
for row in rows:
    print(row)

# define a list to store data to json format
data_list = []

# convert a data to list directionary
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

json_data = json.dumps(data_list, indent=4, cls=DateEncoder)

print(json_data)