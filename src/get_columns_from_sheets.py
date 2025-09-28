import pandas as pd

def get_columns_from_sheets(file_path):
    try:
        # Load the Excel file
        excel_data = pd.ExcelFile(file_path)

        # Iterate through each sheet and get column names
        for sheet_name in excel_data.sheet_names:
            print(f"\nSheet: {sheet_name}")
            sheet_data = pd.read_excel(file_path, sheet_name=sheet_name)
            print("Columns:", sheet_data.columns.tolist())

    except Exception as e:
        print(f"Error reading the Excel file: {e}")

if __name__ == "__main__":
    # Path to the Excel file
    file_path = "src/excel_template/excel_template.xlsx"
    get_columns_from_sheets(file_path)