import sqlite3
import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_mock_data(db_path='sales_data.db', num_records=1000):
    """
    Generates mock sales data and saves it to a SQLite database.
    """
    print(f"Generating {num_records} mock records...")

    # Categories
    regions = ['North', 'South', 'East', 'West']
    products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones']
    payment_methods = ['Credit Card', 'PayPal', 'Bank Transfer']

    # Generate random data
    data = {
        'transaction_id': range(1, num_records + 1),
        'date': [datetime.today() - timedelta(days=np.random.randint(0, 365)) for _ in range(num_records)],
        'region': np.random.choice(regions, num_records),
        'product': np.random.choice(products, num_records),
        'quantity': np.random.randint(1, 10, num_records),
        'unit_price': np.random.uniform(20, 1500, num_records).round(2),
        'payment_method': np.random.choice(payment_methods, num_records)
    }

    df = pd.DataFrame(data)

    # Induce some "dirty" data for the ETL process to clean
    # 1. Missing values in 'payment_method'
    df.loc[np.random.choice(df.index, 20), 'payment_method'] = np.nan
    
    # 2. Duplicate rows
    df = pd.concat([df, df.sample(10)], ignore_index=True)

    print("Data generated. Saving to SQLite...")
    
    # Connect to SQLite (creates file if not exists)
    conn = sqlite3.connect(db_path)
    
    # Write to SQL (replace table if exists)
    df.to_sql('sales_transactions', conn, if_exists='replace', index=False)
    
    conn.close()
    print(f"Success! Database created at: {os.path.abspath(db_path)}")
    print(f"Total rows: {len(df)}")

if __name__ == "__main__":
    generate_mock_data()
