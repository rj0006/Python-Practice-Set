import pandas as pd
import pyodbc
import sqlalchemy

server = 'JANGRA\\MSSQLSERVER01'
database = 'GST_Returns'

# Use Windows Authentication (Trusted_Connection=yes)
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'

print('Connection Established')
conn = pyodbc.connect(connection_string)

# SQL query
sql_query = 'SELECT * FROM GST_Returns'

# Read data into a DataFrame
df = pd.read_sql(sql_query, conn)

print(df)

# Close the connection
conn.close()

# Perform data analysis with pandas
# (e.g., df.head(), df.describe(), df.groupby(), etc.)
