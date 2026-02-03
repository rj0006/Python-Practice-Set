import sys
import requests
import pandas as pd
import json
from datetime import datetime
from pathlib import Path

# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))
from SecretFolder.secrets import EMP_API_URL

def get_docket_status(docket_no):
    url = f"{EMP_API_URL}{docket_no}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data.get("IsSuccess"):
                # Create a dictionary with all the relevant information
                status_info = {
                    'DocketStatus': data.get('DocketStatus', 'N/A'),
                    'CurrentLocation': data.get('CurrentLocation', 'N/A'),
                    'CurrentStatusDateTime': data.get('CurrentStatusDateTime', 'N/A'),
                    'Origin': data.get('Origin', 'N/A'),
                    'Destination': data.get('Destination', 'N/A'),
                    'Consignor': data.get('Consignor', 'N/A'),
                    'Consignee': data.get('Consignee', 'N/A')
                }
                return status_info
            return {'DocketStatus': 'API Error: Not successful'}
        return {'DocketStatus': f'API Error: Status code {response.status_code}'}
    except Exception as e:
        return {'DocketStatus': f'Error: {str(e)}'}

def process_excel_file(input_file, output_file):
    try:
        # Read the Excel file
        df = pd.read_excel(input_file)
        
        # Check if 'DocketNo' column exists
        if 'VNO' not in df.columns:
            raise ValueError("DocketNo column not found in the Excel file")
        
        # Create empty columns for new information
        new_columns = ['DocketStatus', 'CurrentLocation', 'CurrentStatusDateTime', 
                      'Origin', 'Destination', 'Consignor', 'Consignee']
        for col in new_columns:
            df[col] = None
        
        # Process each docket number
        for index, row in df.iterrows():
            status_info = get_docket_status(row['VNO'])
            for key, value in status_info.items():
                df.at[index, key] = value
        
        # Save the results to a new Excel file
        current_time = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file_with_timestamp = f"{output_file.rsplit('.', 1)[0]}_{current_time}.xlsx"
        df.to_excel(output_file_with_timestamp, index=False)
        print(f"Results saved to {output_file_with_timestamp}")
        
    except Exception as e:
        print(f"Error processing Excel file: {str(e)}")

if __name__ == "__main__":
    input_file = "BNG_PANDING_DELIVERY.xlsx"  # Replace with your input file name
    output_file = "docket_status.xlsx"  # Replace with your desired output file name
    process_excel_file(input_file, output_file)
