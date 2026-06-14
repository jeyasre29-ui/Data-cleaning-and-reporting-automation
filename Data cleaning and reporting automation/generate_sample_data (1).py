import pandas as pd
import numpy as np
import random

def generate_dirty_data(file_path="data/raw_sales_data.csv"):
    np.random.seed(42)
    random.seed(42)
    
    n_rows = 1000
    
    # Generate some realistic-ish base data
    dates = pd.date_range(start="2023-01-01", periods=n_rows)
    product_categories = ["Electronics", "Clothing", "Home & Garden", "Sports", "Toys"]
    regions = ["North", "South", "East", "West"]
    
    data = {
        "TransactionID": range(1, n_rows + 1),
        "Date": np.random.choice(dates, n_rows),
        "ProductCategory": np.random.choice(product_categories, n_rows),
        "Region": np.random.choice(regions, n_rows),
        "Quantity": np.random.randint(1, 20, n_rows),
        "UnitPrice": np.random.uniform(10.0, 500.0, n_rows),
    }
    
    df = pd.DataFrame(data)
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    
    # Introduce "dirty" elements
    
    # 1. Missing Values (NaN)
    # Add NaNs to Quantity and UnitPrice
    missing_qty_indices = np.random.choice(df.index, size=int(n_rows * 0.05), replace=False)
    df.loc[missing_qty_indices, "Quantity"] = np.nan
    
    missing_price_indices = np.random.choice(df.index, size=int(n_rows * 0.08), replace=False)
    df.loc[missing_price_indices, "UnitPrice"] = np.nan
    
    # 2. Inconsistent Formatting (string casing, leading/trailing spaces)
    # Mess up ProductCategory
    messy_categories = []
    for cat in df["ProductCategory"]:
        if random.random() < 0.1:
            messy_categories.append(cat.lower())
        elif random.random() < 0.1:
            messy_categories.append(cat.upper())
        elif random.random() < 0.1:
            messy_categories.append("  " + cat + " ")
        else:
            messy_categories.append(cat)
    df["ProductCategory"] = messy_categories
    
    # 3. Duplicates
    # Duplicate some rows
    duplicates = df.sample(n=int(n_rows * 0.03), replace=True)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # 4. Outliers
    # Add a few crazy high quantities
    outlier_indices = np.random.choice(df.index, size=5, replace=False)
    df.loc[outlier_indices, "Quantity"] = np.random.randint(1000, 5000, 5)
    
    # Shuffle the dataset
    df = df.sample(frac=1).reset_index(drop=True)
    
    # Save to CSV
    import os
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    df.to_csv(file_path, index=False)
    print(f"Sample dirty data generated at {file_path}")

if __name__ == "__main__":
    generate_dirty_data()
