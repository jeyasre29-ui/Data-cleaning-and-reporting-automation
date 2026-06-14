import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from jinja2 import Template

def generate_visualizations(df, output_dir="reports/images"):
    """
    Generates summary plots from the cleaned dataset.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    print("Generating visualizations...")
    
    # Set style
    sns.set_theme(style="whitegrid")
    
    # 1. Revenue by Category
    plt.figure(figsize=(10, 6))
    revenue_by_cat = df.groupby("ProductCategory")["Revenue"].sum().sort_values(ascending=False)
    sns.barplot(x=revenue_by_cat.index, y=revenue_by_cat.values, palette="viridis")
    plt.title("Total Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/revenue_by_category.png")
    plt.close()
    
    # 2. Revenue Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df["Revenue"], bins=30, kde=True, color="blue")
    plt.title("Distribution of Transaction Revenue")
    plt.xlabel("Revenue ($)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/revenue_distribution.png")
    plt.close()

    # 3. Quantity per Region
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x="Region", y="Quantity", palette="Set2")
    plt.title("Quantity Distributed by Region")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/quantity_by_region.png")
    plt.close()
    
    print("Visualizations saved.")

def generate_html_report(df, report_path="reports/summary_report.html"):
    """
    Generates an HTML report using the generated visualizations and summary stats.
    """
    print("Generating HTML report...")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    
    # Calculate some summary stats
    total_revenue = df["Revenue"].sum()
    total_transactions = len(df)
    avg_order_value = df["Revenue"].mean()
    
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Data Cleaning & Reporting Summary</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background-color: #f4f4f9; color: #333; }
            .container { max-width: 900px; margin: auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
            h1 { color: #2c3e50; text-align: center; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
            h2 { color: #2980b9; margin-top: 30px; }
            .stats { display: flex; justify-content: space-between; margin: 20px 0; }
            .stat-box { background: #ecf0f1; padding: 15px; border-radius: 5px; width: 30%; text-align: center; box-shadow: inset 0 0 5px rgba(0,0,0,0.05); }
            .stat-box h3 { margin: 0 0 10px 0; font-size: 1.1em; color: #7f8c8d; }
            .stat-box p { margin: 0; font-size: 1.5em; font-weight: bold; color: #27ae60; }
            .img-container { text-align: center; margin: 30px 0; }
            .img-container img { max-width: 100%; height: auto; border: 1px solid #ddd; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
            .footer { text-align: center; margin-top: 40px; font-size: 0.9em; color: #95a5a6; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Automated Data Summary Report</h1>
            
            <h2>Key Performance Indicators</h2>
            <div class="stats">
                <div class="stat-box">
                    <h3>Total Revenue</h3>
                    <p>${{ "{:,.2f}".format(total_revenue) }}</p>
                </div>
                <div class="stat-box">
                    <h3>Total Transactions</h3>
                    <p>{{ total_transactions }}</p>
                </div>
                <div class="stat-box">
                    <h3>Avg Order Value</h3>
                    <p>${{ "{:,.2f}".format(avg_order_value) }}</p>
                </div>
            </div>

            <h2>Visual Summaries</h2>
            
            <div class="img-container">
                <h3>Revenue by Category</h3>
                <img src="images/revenue_by_category.png" alt="Revenue by Category">
            </div>
            
            <div class="img-container">
                <h3>Revenue Distribution</h3>
                <img src="images/revenue_distribution.png" alt="Revenue Distribution">
            </div>
            
            <div class="img-container">
                <h3>Quantity Distributed by Region</h3>
                <img src="images/quantity_by_region.png" alt="Quantity by Region">
            </div>
            
            <div class="footer">
                <p>Report generated automatically by the Python Automation Pipeline.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    template = Template(html_template)
    rendered_html = template.render(
        total_revenue=total_revenue,
        total_transactions=total_transactions,
        avg_order_value=avg_order_value
    )
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)
        
    print(f"HTML report generated at {report_path}")

if __name__ == "__main__":
    df_cleaned = pd.read_csv("data/cleaned_sales_data.csv")
    generate_visualizations(df_cleaned)
    generate_html_report(df_cleaned)
