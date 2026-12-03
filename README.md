# ShopLane — Data Quality & Insights Pipeline

## Project Overview

ShopLane Data Quality & Insights Pipeline is a Python-based data analytics project developed to clean, validate, analyze, and visualize Pakistani online store order data.

The project processes raw order data, removes duplicate records, handles missing and invalid values, standardizes inconsistent text entries, generates data quality reports, and provides an interactive Streamlit dashboard.

## Dataset Information

- Dataset: ShopLane Online Store Orders
- Original Records: 5,120
- Final Cleaned Records: 5,000
- Columns: 11
- Duplicate Records Removed: 120

### Dataset Columns

- order_id
- order_date
- customer_id
- city
- category
- quantity
- unit_price
- payment
- delivery_days
- rating
- is_returned

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- Jupyter Notebook

## Project Features

### 1. Data Cleaning

- Removed duplicate records.
- Handled missing customer IDs.
- Cleaned currency formatting in unit prices.
- Converted mixed date formats into datetime.
- Handled invalid quantities and delivery days.
- Validated ratings between 1 and 5.
- Standardized city, category, and payment names.

### 2. Data Quality Report

The pipeline generates a report containing:

- Original and final dataset shape.
- Number of duplicate records removed.
- Remaining missing values.
- Data types.
- Standardized city and category counts.

### 3. Data Analysis and Visualization

Three charts are generated:

1. Orders by City
2. Orders by Category
3. Payment Method Distribution

### 4. Key Findings

- Total cleaned orders: 5,000
- Highest-order city: Karachi (1,298 orders)
- Most popular category: Fashion (1,189 orders)
- Most used payment method: Cash On Delivery (2,721 orders)

### 5. Interactive Dashboard

The Streamlit dashboard provides:

- Total orders
- Total revenue
- Returned orders
- City filter
- Category filter
- Orders by city chart
- Orders by category chart
- Payment methods chart
- Filtered order records
- Data quality summary

## Project Structure

```text
shoplane-pipeline/
│
├── data/
│   ├── raw/
│   │   └── orders_raw.csv
│   │
│   └── clean/
│       └── orders_clean.csv
│
├── outputs/
│   ├── charts/
│   │   ├── orders_by_city.png
│   │   ├── orders_by_category.png
│   │   └── payment_methods.png
│   │
│   ├── data_quality_report.txt
│   └── findings.txt
│
├── pipeline.py
├── analysis.py
├── app.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone or download the project

Open the project folder in VS Code.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

Run these commands in the project directory.

### Step 1: Run the data cleaning pipeline

```bash
python pipeline.py
```

### Step 2: Generate analysis and charts

```bash
python analysis.py
```

### Step 3: Launch the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Output Files

- `data/clean/orders_clean.csv` — Cleaned dataset
- `outputs/data_quality_report.txt` — Data quality report
- `outputs/findings.txt` — Key analysis findings
- `outputs/charts/` — Generated visualizations

## Conclusion

The ShopLane project demonstrates a reproducible data quality and analytics workflow. It transforms raw e-commerce order data into a cleaned dataset, generates useful business insights, and presents the results through an interactive dashboard.