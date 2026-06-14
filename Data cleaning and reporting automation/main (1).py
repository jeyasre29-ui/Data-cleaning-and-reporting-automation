import os
from generate_sample_data import generate_dirty_data
from cleaner import clean_data, save_cleaned_data
from reporter import generate_visualizations, generate_html_report

def run_pipeline():
    print("=== Starting Data Cleaning & Reporting Pipeline ===\n")
    
    raw_data_path = "data/raw_sales_data.csv"
    cleaned_data_path = "data/cleaned_sales_data.csv"
    
    # 1. Check if raw data exists, if not generate it
    if not os.path.exists(raw_data_path):
        print("Raw data not found. Generating synthetic dirty dataset...")
        generate_dirty_data(raw_data_path)
    else:
        print(f"Using existing raw data at {raw_data_path}")
        
    print("\n--- Step 1: Data Cleaning ---")
    df_cleaned = clean_data(raw_data_path)
    save_cleaned_data(df_cleaned, cleaned_data_path)
    
    print("\n--- Step 2: Visualization and Reporting ---")
    generate_visualizations(df_cleaned, output_dir="reports/images")
    generate_html_report(df_cleaned, report_path="reports/summary_report.html")
    
    print("\n=== Pipeline Completed Successfully! ===")
    print(f"Cleaned Data: {cleaned_data_path}")
    print(f"Summary Report: reports/summary_report.html")

if __name__ == "__main__":
    run_pipeline()
