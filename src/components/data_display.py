import streamlit as st
import pandas as pd
import io
from openpyxl import Workbook

def display_data():
    file_path = "src/excel_template/excel_template.xlsx"
    excel_data = pd.ExcelFile(file_path)

    # Create tabs for each sheet
    tabs = st.tabs(excel_data.sheet_names)

    for tab, sheet_name in zip(tabs, excel_data.sheet_names):
        with tab:
            st.write(f"### {sheet_name}")
            sheet_data = pd.read_excel(file_path, sheet_name=sheet_name)
            st.dataframe(sheet_data)

            # Add download button for Excel file
            output = io.BytesIO()
            workbook = Workbook()
            worksheet = workbook.active
            worksheet.title = sheet_name

            # Add headers
            worksheet.append(sheet_data.columns.tolist())

            # Add data rows
            for row in sheet_data.itertuples(index=False):
                worksheet.append(row)

            workbook.save(output)
            output.seek(0)

            st.download_button(
                label=f"Download {sheet_name} as Excel",
                data=output,
                file_name=f"{sheet_name}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )