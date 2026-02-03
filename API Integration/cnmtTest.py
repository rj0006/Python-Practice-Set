import json

# Provided JSON data
data = '''
{
  "cnmtDetail": [
    {
      "CNNO": "12923CN077397",
      "FROMSTATION": "FARIDABAD",
      "TOSTATION": "PITHAMPUR",
      "STATUS": "IN-TRANSIT FROM (FARIDABAD) ## ON 03/03/2024 ## TO (PITHAMPUR)"
    }
  ],
  "movementDetail": [
    {
      "CNS_VTYPE": "CN",
      "CNS_VNO": "12923CN077397",
      "VDATE": "03/03/2024"
    },
    {
      "CNS_VTYPE": "MFF",
      "CNS_VNO": "12923MF004325"
    }
  ],
  "DeliveryStatus": [],
  "Table3": [
    {
      "INVOICE": "2324013360",
      "INVOICEDATE": "02/03/2024"
    }
  ],
  "Table4": [],
  "Table5": [
    {
      "STS_NAME": "Active",
      "VHM_VNO": "12923VH004541"
    }
  ]
}
'''

# Parse JSON data
json_data = json.loads(data)

# Iterate through the keys and print the data
for key, value in json_data.items():
    print(key)
    print('-' * len(key))  # Print dashes equal to the length of the key
    if isinstance(value, list) and len(value) > 0:
        for item in value:
            print(item)
    else:
        print(value)
    print()  # Add a blank line for better readability
