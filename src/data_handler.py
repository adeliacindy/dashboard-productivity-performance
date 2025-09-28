import pandas as pd
import streamlit as st
import os

def load_excel_data(file_path, sheet_name):
    try:
        return pd.read_excel(file_path, sheet_name=sheet_name)
    except Exception as e:
        st.error(f"Error loading sheet {sheet_name}: {e}")
        return None

def upload_data_interface():
    st.sidebar.header("Upload Excel File")
    uploaded_file = st.sidebar.file_uploader("Choose an Excel file", type="xlsx")

    if uploaded_file:
        # Save the uploaded file temporarily
        temp_file_path = os.path.join("src/data", uploaded_file.name)
        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.sidebar.success("File uploaded successfully!")
        return temp_file_path

    return None