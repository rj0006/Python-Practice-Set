import sys
from zipfile import Path
import requests
from datetime import datetime, timedelta
import json
from pathlib import Path

# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))

from SecretFolder.secrets import VECV_PARTNER_HEADER, VECV_PARTNER_URL
# URL for the POST request
url = VECV_PARTNER_URL
# Input parameters

headers = VECV_PARTNER_HEADER

vno = input("Enter vehicle Chasis number : ")  # Dynamically or from some other source

# Get current date and time
current_datetime = datetime.now()
startDateTime = current_datetime.replace(hour=0, minute=0, second=1)
startDateTimeStr = startDateTime.strftime('%Y%M%D%H%M%S')
endDateTime = current_datetime.replace(hour=23, minute=59, second=59)
endDateTimeStr = endDateTime.strftime('%Y%M%D%H%M%S')

parameters = {
    "startDateTime": startDateTimeStr, 
    "chassisno": ['MC2BBSRF0PA087496'],
    "endDateTime": endDateTimeStr,
    "latestOnly": True
}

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
    result_json = response.json()
    
    # Extract the 'value' field and parse it JSON  
    # value_json = json.loads(result_json)
    
    print(json.dumps(result_json, indent=2))
else:
    print(f"Error: {response.status_code} - {response.text}")
