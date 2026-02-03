import json

# Sample JSON data
json_data = '''
[
  {
    "ErrorMessage": null,
    "GSTIN": "05AAACD5767E1ZT",
    "DocNo": null,
    "Date": "25/03/2024 12:16:27 AM",
    "Old_EWayBill": 0,
    "EWayBill": 341000798954,
    "ValidUpTo": "",
    "IsSuccess": "true",
    "ErrorCode": null,
    "VehicleNo": null,
    "SupplierState": null,
    "EWBDetails": {
      "validUpto": "16/03/2018 11:59:00 PM",
      "docDate": "12/03/2018",
      "docNo": "340156789",
      "itemList": [
        {
          "cessNonAdvol": 0.0,
          "productDesc": "cotton"
        },
        {
          "cessNonAdvol": 0.0,
          "productDesc": "dhoti"
        }
      ],
      "VehiclListDetails": [
        {
          "enteredDate": "14/03/2018 04:06:00 PM",
          "transDocNo": "444468"
        },
        {
          "enteredDate": "14/03/2018 03:31:00 PM",
          "transDocNo": "340156789"
        }
      ]
    },
    "Alert": null
  }
]
'''

# Parse JSON data
data = json.loads(json_data)

# Accessing elements
for item in data:
    GSTIN = item.get("GSTIN")
    Date = item.get("Date")
    EWayBill = item.get("EWayBill")
    EWBDetails = item.get("EWBDetails")

    print("GSTIN:", GSTIN)
    print("Date:", Date)
    print("EWayBill:", EWayBill)

    # Check if EWBDetails exists and is a dictionary
    print(isinstance(EWBDetails, dict))
    if isinstance(EWBDetails, dict):
        print("EWBDetails exists:")
        validUpto = EWBDetails.get("validUpto")
        print("Valid Up To:", validUpto)

        print("Item List:")
        for item in EWBDetails.get("itemList", []):
            productDesc = item.get("productDesc")
            print("- Product Description:", productDesc)

        print("Vehicle List Details:")
        for vehicle in EWBDetails.get("VehiclListDetails", []):
            enteredDate = vehicle.get("enteredDate")
            transDocNo = vehicle.get("transDocNo")
            print("- Entered Date:", enteredDate)
            print("- Transaction Document No.:", transDocNo)
    else:
        print("EWBDetails is not a dictionary")
