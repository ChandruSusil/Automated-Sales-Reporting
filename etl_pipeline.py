import pandas as pd
from sqlalchemy import create_engine
import time
import os

# --- Configuration ---
DB_PATH = 'sales_data.db'
OUTPUT_FILE = 'sales_report.xlsx'
DB_CONNECTION_STR = f'sqlite:///{DB_PATH}'

def extract_data():
    """Extracts raw data from the SQL database."""
    print("--- Step 1: Extract ---")
    start_time = time.time()
    
    try:
        engine = create_engine(DB_CONNECTION_STR)
        query = "SELECT * FROM sales_transactions"
        df = pd.read_sql(query, engine)
        
        duration = time.time() - start_time
        print(f"Extracted {len(df)} rows in {duration:.4f} seconds.")
        return df
    except Exception as e:
        print(f"Error during extraction: {e}")
        return None

def transform_data(df):
    """Cleans and transforms the data."""
    print("--- Step 2: Transform ---")
    
    if df is None or df.empty:
        print("No data to transform.")
        return None
    
    # 1. Handling Missing Values
    missing_count = df['payment_method'].isna().sum()
    print(f"Found {missing_count} missing values in 'payment_method'. Filling with 'Unknown'.")
    df['payment_method'] = df['payment_method'].fillna('Unknown')
    
    # 2. Removing Duplicates
    initial_rows = len(df)
    df.drop_duplicates(inplace=True)
    duplicates_removed = initial_rows - len(df)
    print(f"Removed {duplicates_removed} duplicate rows.")
    
    # 3. Feature Engineering: Total Sales Amount
    # Ensure numeric types
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(0)
    df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce').fillna(0.0)
    
    df['total_sales'] = df['quantity'] * df['unit_price']
    
    # 4. Aggregation: Sales by Region
    region_summary = df.groupby('region')['total_sales'].sum().reset_index()
    region_summary = region_summary.sort_values(by='total_sales', ascending=False)
    
    # 5. Aggregation: Top Products
    product_summary = df.groupby('product')['total_sales'].sum().reset_index()
    product_summary = product_summary.sort_values(by='total_sales', ascending=False)
    
    print("Transformation complete.")
    return df, region_summary, product_summary

def load_data(df, region_summary, product_summary):
    """Loads the transformed data into an Excel file."""
    print("--- Step 3: Load ---")
    
    try:
        with pd.ExcelWriter(OUTPUT_FILE, engine='openpyxl') as writer:
            # Sheet 1: Executive Summary (Aggregations)
            region_summary.to_excel(writer, sheet_name='Sales by Region', index=False)
            product_summary.to_excel(writer, sheet_name='Top Products', index=False)
            
            # Sheet 2: Cleaned Raw Data
            df.to_excel(writer, sheet_name='Cleaned Data', index=False)
            
        print(f"Successfully saved report to: {os.path.abspath(OUTPUT_FILE)}")
    except Exception as e:
        print(f"Error during loading: {e}")

def run_etl_pipeline():
    """Main function to execute the ETL pipeline."""
    print("Starting ETL Pipeline...")
    overall_start = time.time()
    
    # Extract
    raw_data = extract_data()
    
    # Transform
    if raw_data is not None:
        cleaned_data, region_sum, product_sum = transform_data(raw_data)
        
        # Load
        load_data(cleaned_data, region_sum, product_sum)
        
    overall_duration = time.time() - overall_start
    print(f"ETL Job Completed in {overall_duration:.4f} seconds.")

if __name__ == "__main__":
    run_etl_pipeline()
