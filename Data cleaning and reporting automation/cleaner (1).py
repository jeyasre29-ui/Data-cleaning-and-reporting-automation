import pandas as pd
import numpy as np

def clean_data(file_path):
    """
    Loads raw data and performs cleaning steps:
    1. Standardize text columns
    2. Remove duplicates
    3. Handle missing values
    4. Handle outliers
    """
    print(f"Loading raw data from {file_path}")
    df = pd.read_csv(file_path)
    
    # 1. Standardize Text (ProductCategory)
    if 'ProductCategory' in df.columns:
        df['ProductCategory'] = df['ProductCategory'].astype(str).str.strip().str.title()
        print("Standardized 'ProductCategory' column.")

    # 2. Remove Duplicates
    initial_rows = len(df)
    df = df.drop_duplicates(subset=['TransactionID', 'Date', 'ProductCategory', 'Region', 'Quantity', 'UnitPrice'])
    final_rows = len(df)
    print(f"Removed {initial_rows - final_rows} duplicate rows.")

    # 3. Handle Missing Values
    # For Quantity, let's fill with median of the category
    if 'Quantity' in df.columns:
        missing_qty = df['Quantity'].isnull().sum()
        df['Quantity'] = df.groupby('ProductCategory')['Quantity'].transform(lambda x: x.fillna(x.median()))
        print(f"Imputed {missing_qty} missing values in 'Quantity' with category median.")
        
    # For UnitPrice, let's also fill with median of the category
    if 'UnitPrice' in df.columns:
        missing_price = df['UnitPrice'].isnull().sum()
        df['UnitPrice'] = df.groupby('ProductCategory')['UnitPrice'].transform(lambda x: x.fillna(x.median()))
        print(f"Imputed {missing_price} missing values in 'UnitPrice' with category median.")
        
    # Recalculate Revenue since we imputed Quantity and UnitPrice
    if 'Quantity' in df.columns and 'UnitPrice' in df.columns:
        df['Revenue'] = df['Quantity'] * df['UnitPrice']
        
    # 4. Handle Outliers
    # Cap Quantity at the 99th percentile
    if 'Quantity' in df.columns:
        cap_val = df['Quantity'].quantile(0.99)
        outliers_count = (df['Quantity'] > cap_val).sum()
        df.loc[df['Quantity'] > cap_val, 'Quantity'] = cap_val
        print(f"Capped {outliers_count} outliers in 'Quantity' at the 99th percentile ({cap_val:.2f}).")
        
        # Recalculate revenue again
        df['Revenue'] = df['Quantity'] * df['UnitPrice']

    return df

def save_cleaned_data(df, output_path):
    import os
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")

if __name__ == "__main__":
    df_cleaned = clean_data("data/raw_sales_data.csv")
    save_cleaned_data(df_cleaned, "data/cleaned_sales_data.csv")
