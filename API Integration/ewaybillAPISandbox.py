import requests
import json
from datetime import datetime

import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(root))

from SecretFolder.secrets import SANDBOX_WEBTEL_URL, WEBTEL_HEADER, SANDBOX_WEBTEL_PARAMETER
# URL for the POST request
url = SANDBOX_WEBTEL_URL

headers = WEBTEL_HEADER
parameters = SANDBOX_WEBTEL_PARAMETER

# request
response = requests.post(url, json=parameters, headers = headers)

# Check if the request was successful status code 200
if response.status_code == 200:
    # Parse the JSON response
    response_string = response.json()
    
    response_list = json.loads(response_string)

    # Accessing elements
    for item in response_list:
        GSTIN = item.get("GSTIN")
        
        Date = item.get("Date")
        date_object = datetime.strptime(Date, '%d/%m/%Y %I:%M:%S %p')
        formatted_date = date_object.strftime('%Y-%m-%d')

        EWayBill = item.get("EWayBill")
        EWBDetails = item.get("EWBDetails")
        
        print("GSTIN:", GSTIN)
        print("Date:", formatted_date)
        print("EWayBill:", EWayBill)

        if EWBDetails:
            print('EWBDetails: ', type(EWBDetails))
            # Check if EWBDetails is a dictionary
            EWBDetails_json = json.loads(EWBDetails)
            validUpto = EWBDetails_json.get("validUpto")
            
            print("Valid Up To:", validUpto)

            print("Item List:")
            for item in EWBDetails_json.get("itemList", []):
                productDesc = item.get("productDesc")
                print("- Product Description:", productDesc)

            print("Vehicle List Details:")
            for vehicle in EWBDetails_json.get("VehiclListDetails", []):
                enteredDate = vehicle.get("enteredDate")
                transDocNo = vehicle.get("transDocNo")
                print("- Entered Date:", enteredDate)
                print("- Transaction Document No.:", transDocNo)
        else:
            ErrorMessage = item.get('ErrorMessage')
            print('ErrorMessage: ', ErrorMessage)
else:
    print(f"Error: {response.status_code} - {response.text}")
