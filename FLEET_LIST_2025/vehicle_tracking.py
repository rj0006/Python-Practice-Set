import sys
from zipfile import Path
import pandas as pd
import requests
from datetime import datetime
import json
import time

# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))

from SecretFolder.secrets import VECV_PARTNER_HEADER, VECV_PARTNER_URL

def read_vehicle_list(excel_file):
    """Read the vehicle list from Excel file"""
    try:
        df = pd.read_excel(excel_file)
        print("\nColumns found in Excel file:")
        for col in df.columns:
            print(f"- {col}")
            
        # Verify required columns exist
        required_columns = ['S.No.', 'Chassis Number', 'Vehicle Number', 'Model', 'Brand', 'Emission Norm']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"\nWarning: Missing required columns: {missing_columns}")
            return None
            
        return df
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None

def get_my_eicher_data(chassis_no, start_datetime, end_datetime):
    """Get data from MyEicher API"""
    url = VECV_PARTNER_URL
    headers = VECV_PARTNER_HEADER
    payload = {
        "startDateTime": start_datetime,
        "endDateTime": end_datetime,
        "chassisno": [chassis_no],
        "latestOnly": True
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        return response.json()
    except Exception as e:
        print(f"Error getting MyEicher data for chassis {chassis_no}: {e}")
        return None

def process_eicher_response(response_data, vehicle_no, chassis_no):
    """Process API response and return formatted data"""
    result = {
        'Vehicle No': vehicle_no,
        'chassisNo': chassis_no,
        'lattitude': None,
        'longitude': None,
        'odometer': None,
        'Status': 'FALSE',
        'Message': None,
        'Model': None,
        'Brand': None,
        'Emission Norm': None
    }
    
    if not response_data:
        result['Message'] = 'No response from API'
        return result
        
    # Handle list response
    if isinstance(response_data, list) and response_data:
        data = response_data[0]
        if 'positiondata' in data and data['positiondata']:
            pos_data = data['positiondata'][0]
            result.update({
                'Status': 'TRUE',
                'Message': 'Data found',
                'lattitude': pos_data.get('lattitude'),
                'longitude': pos_data.get('longitude'),
                'odometer': pos_data.get('odometer')
            })
        elif 'message' in data and data['message'] == "No Record Found":
            result['Message'] = 'No Record Found'
    
    # Handle error response
    elif isinstance(response_data, dict):
        result['Message'] = response_data.get('message', 'Chassis number is not subscribed')
    
    return result

def main():
    # Read the Excel file
    excel_file = "VEHICLE_LIST_MASTER.xlsx"
    print(f"\nReading vehicle list from: {excel_file}")
    
    df = read_vehicle_list(excel_file)
    if df is None:
        return
    
    print(f"\nFound {len(df)} vehicles in Excel file")
    
    # Get current date in required format
    now = datetime.now()
    start_datetime = int(now.strftime("%Y%m%d000000"))
    end_datetime = int(now.strftime("%Y%m%d235959"))
    
    # Process each vehicle and store results
    results = []
    
    for index, row in df.iterrows():
        chassis_no = str(row['Chassis Number'])
        vehicle_no = str(row['Vehicle Number'])
        
        print(f"Processing vehicle {index + 1}/{len(df)}: {vehicle_no} (Chassis: {chassis_no})")
        
        # Get data from MyEicher API
        response_data = get_my_eicher_data(chassis_no, start_datetime, end_datetime)
        
        # Process the response
        result = process_eicher_response(response_data, vehicle_no, chassis_no)
        
        # Add additional vehicle information from Excel
        result.update({
            'Model': row['Model'],
            'Brand': row['Brand'],
            'Emission Norm': row['Emission Norm']
        })
        
        results.append(result)
        
        # Add a small delay between requests
        time.sleep(1)
    
    # Create DataFrame and save to Excel
    results_df = pd.DataFrame(results)
    
    # Reorder columns
    column_order = [
        'Vehicle No', 'chassisNo', 'lattitude', 'longitude', 'odometer', 
        'Status', 'Message', 'Model', 'Brand', 'Emission Norm'
    ]
    results_df = results_df[column_order]
    
    # Save to Excel
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f'vehicle_status_{timestamp}.xlsx'
    results_df.to_excel(output_file, index=False)
    
    print(f"\nResults saved to: {output_file}")
    
    # Display summary
    print("\nSummary:")
    print(f"Total vehicles processed: {len(results_df)}")
    print(f"Active vehicles: {len(results_df[results_df['Status'] == 'TRUE'])}")
    print(f"Inactive/Error vehicles: {len(results_df[results_df['Status'] == 'FALSE'])}")

if __name__ == "__main__":
    main()
