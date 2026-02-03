import pathlib
import sys
import requests
import json
import pandas as pd
import json
from datetime import datetime

# projepathlib.Pathoot (one level up)
ROOT = pathlib.Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))

from SecretFolder.secrets import CNTRACK_URL

def get_consignment_status(vno):
    url = CNTRACK_URL
    payload = json.dumps({
        "interface": "RestAPI",
        "method": "GetConsignmentDetail",
        "parameters": {
            "VNO": vno
        },
        "token": "MLPL"
    })
    headers = {
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.request("GET", url, headers=headers, data=payload)
        if response.status_code == 200:
            data = response.json()
            if data.get("Successful"):
                # Parse the Value string as JSON
                value_data = json.loads(data["Value"])
                # Extract status from cnmtDetail
                if "cnmtDetail" in value_data and len(value_data["cnmtDetail"]) > 0:
                    return value_data["cnmtDetail"][0].get("STATUS", "Status not found")
            return "Unable to get status"
    except Exception as e:
        return f"Error: {str(e)}"
    
    return "Failed to get response"

def process_excel_file(input_file, output_file):
    try:
        # Read the Excel file
        df = pd.read_excel(input_file)
        
        # Check if 'VNO' column exists
        if 'VNO' not in df.columns:
            raise ValueError("VNO column not found in the Excel file")
        
        # Create a new column for status
        df['Status'] = df['VNO'].apply(get_consignment_status)
        
        # Save the results to a new Excel file
        df.to_excel(output_file, index=False)
        print(f"Results saved to {output_file}")
        
    except Exception as e:
        print(f"Error processing Excel file: {str(e)}")

if __name__ == "__main__":
    input_file = "BNG_PANDING_DELIVERY.xlsx"  # Replace with your input file name
    output_file = "output_with_status.xlsx"  # Replace with your desired output file name
    process_excel_file(input_file, output_file)
