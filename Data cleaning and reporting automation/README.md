# Data Cleaning Automation

This project is an automated Python pipeline for generating, cleaning, and reporting on sales data. It takes raw (or synthetic) data, processes it to fix errors and inconsistencies, and outputs clean data along with a detailed HTML summary report and visualizations.

## Project Structure

* `main.py` - The entry point for the pipeline. Orchestrates data generation, cleaning, and reporting.
* `cleaner.py` - Contains the logic for cleaning the raw data and saving the final dataset.
* `reporter.py` - Generates data visualizations and compiles an HTML summary report.
* `generate_sample_data.py` - Generates synthetic "dirty" sales data for testing the pipeline if no raw data is found.
* `requirements.txt` - Lists the Python dependencies required to run the project.
* `data/` - Directory storing the input `raw_sales_data.csv` and the output `cleaned_sales_data.csv`.
* `reports/` - Directory storing the output `summary_report.html` and any generated images/visualizations.

## Usage

1. **Install Dependencies**
   Ensure you have the required Python libraries installed:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Pipeline**
   Execute the main script to start the automation:
   ```bash
   python main.py
   ```
   
   The script will:
   * Generate raw data if `data/raw_sales_data.csv` doesn't exist.
   * Clean the data using the rules in `cleaner.py`.
   * Save the cleaned data to `data/cleaned_sales_data.csv`.
   * Create visualizations in `reports/images/`.
   * Generate a final HTML report at `reports/summary_report.html`.

## Outputs

After running the pipeline, check the `reports` directory for a visual summary of the data and the `data` directory for the clean CSV ready for analysis!
