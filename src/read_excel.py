import pandas as pd

def read_excel_file(file_path):
    try:
        # Load the Excel file
        excel_data = pd.ExcelFile(file_path)

        # Iterate through each sheet and print its content
        for sheet_name in excel_data.sheet_names:
            print(f"\nSheet: {sheet_name}")
            sheet_data = pd.read_excel(file_path, sheet_name=sheet_name)
            print(sheet_data.head())  # Display the first few rows of the sheet

    except Exception as e:
        print(f"Error reading the Excel file: {e}")

if __name__ == "__main__":
    # Path to the Excel file
    file_path = "src/excel_template/excel_template.xlsx"
    read_excel_file(file_path)