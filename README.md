# Dashboard Productivity Performance

This project is a Streamlit-based dashboard for monitoring productivity and performance metrics. It includes the following features:

- **Login with Role-Based Permissions**: Three roles (Div Head, TL, Collector) with different view permissions.
- **KPI Dashboard**: Visualize key performance indicators.
- **Export Raw Data**: Download raw data from the Excel file.
- **Daily Updates**: Automatically updates data from the Excel file.

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd dashboard-productivity-performance
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App
To start the Streamlit app, run:
```bash
streamlit run src/app.py
```

### Folder Structure
- `src/`: Contains the source code for the Streamlit app.
- `data/`: Place your Excel file here.

### Features
- **Login**: Secure login with role-based access.
- **Dashboard**: Interactive visualizations for KPIs.
- **Export**: Download raw data as a file.

### License
This project is licensed under the MIT License.