import sys
import requests
import json
from pathlib import Path

# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
# URL for the POST request

from SecretFolder.secrets import WEBTEL_PARAMETERS_HR, WEBTEL_PARAMETERS_KA, WEBTEL_PARAMETERS_MH, WEBTEL_PARAMETERS_MP, WEBTEL_URL, WEBTEL_HEADER, WEBTEL_PARAMETERS
url = WEBTEL_URL
headers = WEBTEL_HEADER
parameters = WEBTEL_PARAMETERS

# Ask user for ewbNo input
ewb_no = input("Enter ewbNo: ")

# Update ewbNo in parameters
parameters["ewbNo"] = int(ewb_no)

# Ask user to select GSTIN, EWBUserName, EWBPassword
print("Select the state:")
print("1. Haryana")
print("2. Madhya Pradesh") # 641588176059
print("3. Karnataka")
print("4. Maharastra")
choice = input("Enter your choice (1/2/3): ")

# Haryana
if choice == "1":
    parameters.update(WEBTEL_PARAMETERS_HR)  
# Madhya Pradesh
elif choice == "2":
    parameters.update(WEBTEL_PARAMETERS_MP)
# Karnataka
elif choice == "3":
    parameters.update(WEBTEL_PARAMETERS_KA)
# Maharastra
elif choice == "4":
    parameters.update(WEBTEL_PARAMETERS_MH)
else:
    print("Invalid choice!")

# POST request body
data = {
    "method": "post",
    "url": url,
    "json": parameters
}

# request
response = requests.post(url, json=parameters, headers = headers)

# Check if the request was successful status code 200
if response.status_code == 200:
    # Parse the JSON response
    response_string = response.json()
    
    response_list = json.loads(response_string)
    
    for item in response_list:
        if "EWBDetails" in item:
            item["EWBDetails"] = json.loads(item["EWBDetails"])
    
    print(json.dumps(response_list, indent=2))
    
else:
    print(f"Error: {response.status_code} - {response.text}")
