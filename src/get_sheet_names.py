import pandas as pd

def get_sheet_names(file_path):
    try:
        # Load the Excel file
        excel_data = pd.ExcelFile(file_path)

        # Get the sheet names
        sheet_names = excel_data.sheet_names
        print("Sheet names:", sheet_names)
        return sheet_names

    except Exception as e:
        print(f"Error reading the Excel file: {e}")

if __name__ == "__main__":
    # Path to the Excel file
    file_path = "src/excel_template/excel_template.xlsx"
    get_sheet_names(file_path)