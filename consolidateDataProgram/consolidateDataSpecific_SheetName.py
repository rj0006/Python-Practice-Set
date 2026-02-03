import pandas as pd
from openpyxl import load_workbook
import os

def merge_excel_sheets(input_folder, output_file, sheets_to_merge):
    # Initialize an empty DataFrame to store the merged data
    merged_df = pd.DataFrame()

    # Iterate through each file in the input folder
    for filename in os.listdir(input_folder):
        if filename.endswith(".xlsx"):
            file_path = os.path.join(input_folder, filename)

            # Load the Excel file
            workbook = load_workbook(file_path, read_only=True)

            # Iterate through each specified sheet in the workbook
            for sheet_name in sheets_to_merge:
                if sheet_name in workbook.sheetnames:
                    # Read data from the current sheet into a DataFrame
                    sheet_df = pd.read_excel(file_path, sheet_name)

                    # Append the data to the merged DataFrame
                    merged_df = pd.concat([merged_df, sheet_df], ignore_index=True)

    # Write the merged data to a new Excel file
    merged_df.to_excel(output_file, index=False)

if __name__ == "__main__":
    # Specify the input folder containing Excel files
    input_folder = r'C:\Users\lenovo\Downloads\GST Reco\ExpressGST\FY2022-23'

    # Specify the output file for merged data
    output_file = 'C:/Users/lenovo/Downloads/GST Reco/ExpressGST/FY2022-23/merged_data.xlsx'

    # Specify the sheets to merge
    sheets_to_merge = ['B2B']  # Add your sheet names here

    # Call the merge function
    merge_excel_sheets(input_folder, output_file, sheets_to_merge)

    print(f"Merging complete. Data written to {output_file}")
