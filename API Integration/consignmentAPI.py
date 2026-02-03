import os
import requests
import json
import sys
from pathlib import Path

# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))

from SecretFolder.secrets import CNTRACK_URL

url = CNTRACK_URL
# Input parameters
print("Using URL:", url)
parameters = {
    "interface": "RestAPI",
    "method": "GetConsignmentDetail",
    "parameters": {"VNO": "12923CN003453"},
    "token": "MLPL"
}

# POST request
response = requests.post(url, json=parameters)

if response.status_code == 200:
    result_json = response.json()
    # Some APIs return a JSON string inside a field named 'Value'
    value_json = json.loads(result_json.get('Value', '{}'))

    for detail in value_json.get('cnmtDetail', []):
        voucherDate = detail.get('VDATE')
        voucherNo = detail.get('CNNO')
        print(voucherNo, voucherDate)
else:
    print(f"Error: {response.status_code} - {response.text}")
