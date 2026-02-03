# Consolidate all workbook and sheets Working accurate

import os
import pandas as pd
from openpyxl import load_workbook

# Function to consolidate Excel files
def consolidate_excel_files(folder_path, output_file):
    # Initialize an empty DataFrame to store the consolidated data
    consolidated_df = pd.DataFrame()

    # Iterate through each file in the folder
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".xlsx"):
            file_path = os.path.join(folder_path, file_name)

            # Load the Excel file
            workbook = load_workbook(file_path, read_only=True)

            # Iterate through each sheet in the workbook
            for sheet_name in workbook.sheetnames:
                # Read data from the current sheet into a DataFrame
                sheet_df = pd.read_excel(file_path, sheet_name)

                # Append the data to the consolidated DataFrame
                consolidated_df = consolidated_df._append(sheet_df, ignore_index=True)

    # Write the consolidated data to a new Excel file
    consolidated_df.to_excel(output_file, index=False)

# Folder path containing Excel files
express_gst_folder = r'C:\Users\lenovo\Downloads\GST Reco\ExpressGST'

# Output file for consolidated data
output_file = 'consolidated_data.xlsx'

# Call the consolidation function
consolidate_excel_files(express_gst_folder, output_file)

print(f"Consolidation complete. Data written to {output_file}")
