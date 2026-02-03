import sys
import pandas as pd
import requests
from datetime import datetime
import json
import time
from pathlib import Path
# project root (one level up)
ROOT = Path(__file__).resolve().parents[1]   
sys.path.insert(0, str(ROOT))

from SecretFolder.secrets import FLEETX_API_HEADER, FLEETX_API_URL
def read_fleetx_excel(excel_file):
    """Read the FleetX Excel file"""
    try:
        df = pd.read_excel(excel_file)
        print("\nColumns found in Excel file:")
        for col in df.columns:
            print(f"- {col}")
            
        required_columns = ['Vehicle No', 'FROM', 'TO', 'TOTAL KM']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"\nWarning: Missing required columns: {missing_columns}")
            return None
            
        return df
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None

def get_fleetx_distance(vehicle_no, from_date, to_date):
    """Get distance data from FleetX API"""
    # Convert Excel datetime to required format
    from_str = from_date.strftime("%Y-%m-%d %H:%M:%S")
    to_str = to_date.strftime("%Y-%m-%d %H:%M:%S")
    
    url = FLEETX_API_URL
    headers = FLEETX_API_HEADER
    params = {
        "from": from_str,
        "to": to_str,
        "vehicleNumber": vehicle_no
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data and isinstance(data, list) and len(data) > 0:
            return data[0].get('distance', 0)
        return 0
        
    except Exception as e:
        print(f"Error getting FleetX data for vehicle {vehicle_no}: {e}")
        return None

def main():
    # Read the Excel file
    excel_file = "GET_TOTAL_KM_FROM_FLEETX_API.xlsx"
    print(f"\nReading vehicle list from: {excel_file}")
    
    df = read_fleetx_excel(excel_file)
    if df is None:
        return
    
    print(f"\nFound {len(df)} vehicles in Excel file")
    
    # Process each vehicle and update total km
    updated_count = 0
    error_count = 0
    
    for index, row in df.iterrows():
        vehicle_no = str(row['Vehicle No'])
        from_date = pd.to_datetime(row['FROM'])
        to_date = pd.to_datetime(row['TO'])
        
        # Skip if TOTAL KM is already filled
        if pd.notna(row['TOTAL KM']):
            print(f"\nSkipping vehicle {index + 1}/{len(df)}: {vehicle_no} (Already processed)")
            updated_count += 1
            continue
        
        print(f"\nProcessing vehicle {index + 1}/{len(df)}: {vehicle_no}")
        print(f"Period: {from_date} to {to_date}")
        
        # Get distance from FleetX API
        distance = get_fleetx_distance(vehicle_no, from_date, to_date)
        
        if distance is not None:
            # Update the DataFrame
            df.at[index, 'TOTAL KM'] = round(distance, 2)
            print(f"Updated distance: {distance} km")
            
            # Try to save after each successful update
            try:
                df.to_excel(excel_file, index=False)
                print(f"Saved update to {excel_file}")
                updated_count += 1
            except PermissionError:
                print(f"WARNING: Could not save to {excel_file} - please close the file and run the script again")
                return  # Exit the script if we can't save
            except Exception as e:
                print(f"Error saving file: {e}")
                return  # Exit the script if we can't save
        else:
            print(f"Failed to get distance for vehicle {vehicle_no}")
            error_count += 1
        
        # Add a small delay between requests
        time.sleep(1)
    
    # Display summary
    print("\nSummary:")
    print(f"Total vehicles processed: {len(df)}")
    print(f"Successfully updated: {updated_count}")
    print(f"Errors: {error_count}")
    print(f"\nAll updates have been saved to the original file: {excel_file}")

if __name__ == "__main__":
    main()
