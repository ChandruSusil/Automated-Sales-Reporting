# Automated Sales Reporting Pipeline

An enterprise-grade ETL (Extract, Transform, Load) solution designed to automate the generation of sales performance reports. This pipeline seamlessly integrates with SQL databases to extract raw transaction data, utilizes Pandas for advanced data cleaning and aggregation, and leverages OpenPyXL to produce formatted, boardroom-ready Excel deliverables.

## Key Features

*   **Automated Extraction**: Robust SQL connectivity via `SQLAlchemy` for reliable data ingestion from SQLite, PostgreSQL, or MySQL.
*   **Intelligent Transformation**: Automated handling of missing values, duplicate detection, and dynamic KPI calculation (e.g., Regional Sales, Product Performance).
*   **Business Intelligence**: Generates multi-sheet Excel reports with separated raw data and executive summaries.
*   **Zero-Config Deployment**: Includes mock data generation for immediate local testing and validation.

## Technical Stack

*   **Python 3.12+**
*   **Pandas** (Data Manipulation)
*   **SQLAlchemy** (Database ORM)
*   **OpenPyXL** (Excel Reporting)

## Usage

1.  **Initialize Environment**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run Pipeline**:
    ```bash
    python etl_pipeline.py
    ```
