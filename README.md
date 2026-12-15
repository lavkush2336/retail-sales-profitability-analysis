# Retail Sales & Profitability Analysis

An end-to-end retail analytics project using Python, SQLite, SQL, and Microsoft Excel to examine sales performance, regional profitability, product performance, customer segments, and discount patterns.

## Project Overview

This project analyses 10,194 order-line records from the Tableau Sample - Superstore educational dataset. The objective is to turn transaction data into practical findings that can inform pricing, discount, regional, and product-level decisions.

## Dataset and Source

- **Dataset:** Tableau Sample - Superstore
- **Source:** [Tableau Sample Data](https://public.tableau.com/app/resources/sample-data)
- **Workbook used:** `Sample - Superstore.xls`
- **Records imported:** 10,194 rows from the `Orders` worksheet

The raw dataset is not committed to this repository. To reproduce the analysis, download the Sample - Superstore workbook from Tableau, export its **Orders** worksheet as a CSV, and save it locally as `data/Sample - Superstore.csv`.

This is an educational sample dataset. The findings do not represent the actual business performance of Tableau, Tata 1mg, or any other company.

## Business Questions

1. What are the overall sales, profit, and profit margin?
2. Which geographical regions contribute the most profit?
3. Which product sub-categories generate losses?
4. How do customer segments perform?
5. How are discount levels associated with profitability?
6. How do monthly sales and profit vary over time?

## Tools and Technologies

- Python 3 (standard library)
- SQLite
- SQL
- Microsoft Excel
- Excel PivotTables and PivotCharts
- Git and GitHub

## Project Workflow

1. Exported the `Orders` worksheet from the Sample - Superstore workbook to CSV.
2. Used Python to validate required columns, normalize field names, parse dates, and load 10,194 records into SQLite.
3. Wrote six SQL analyses covering overall performance, regional performance, product profitability, customer segments, discount impact, and monthly trends.
4. Built Excel PivotTables and PivotCharts for regional, sub-category, and discount profitability.
5. Summarized the findings as business observations and recommendations.

## Key Findings

### 1. Discount and Profitability

- Transactions with no discount generated approximately **326,718.59** in profit.
- The high-discount band generated a loss of approximately **100,029.73**.
- The medium-discount band generated a loss of approximately **35,990.96**.

**Recommendation:** Review discount approval rules and evaluate heavily discounted orders using both sales and profit measures. These results show an association in this dataset; they do not establish that discounts alone caused the losses.

### 2. Regional Profitability

- The West region generated approximately **110,798.82** in profit, with a profit margin of approximately **14.98%**.
- The Central region generated approximately **39,865.31** in profit, with a profit margin of approximately **7.92%**.

**Recommendation:** Investigate regional product mix, pricing, and discount patterns to understand the lower margin in Central.

### 3. Product Sub-category Profitability

- Tables generated approximately **208,020.18** in sales but recorded a loss of approximately **17,753.21**.
- Bookcases and Supplies also recorded negative profits.

**Recommendation:** Review pricing, costs, and discounting for loss-making sub-categories.

## Repository Structure

```text
retail-sales-profitability-analysis/
├── data/                         # Local source CSV; excluded from Git
├── screenshots/
│   ├── dashboard.png
│   └── sql-query-results.png      # Add this screenshot after capturing it
├── .gitignore
├── analysis.sql
├── load_data.py
├── run_queries.py
├── Retail_Analysis_Final.xlsx
└── README.md
```

The raw CSV and generated SQLite database are excluded from version control. Download the source file and recreate the database locally using the instructions below.

## How to Run (Windows PowerShell)

### Prerequisites

- Python 3
- Microsoft Excel (to view the workbook and export the source worksheet)
- The Tableau Sample - Superstore workbook

The Python scripts use standard-library modules; no third-party Python packages are required.

### 1. Clone the repository

```powershell
git clone https://github.com/lavkush2336/retail-sales-profitability-analysis.git
cd retail-sales-profitability-analysis
```

### 2. Download and prepare the dataset

1. Open the [Tableau Sample Data page](https://public.tableau.com/app/resources/sample-data) and download the Sample - Superstore workbook.
2. Open the workbook in Excel and select the **Orders** worksheet.
3. Export or save that worksheet as a CSV file.
4. Create a folder named `data` in the repository root.
5. Save the CSV as `data/Sample - Superstore.csv`.

The expected local path is:

```text
data/Sample - Superstore.csv
```

### 3. Create the SQLite database

Run from the repository root:

```powershell
python load_data.py
```

The script validates the required columns, converts dates to ISO format, creates `retail_analysis.db`, and imports the CSV rows into the `orders` table. Running it again replaces the existing `orders` table with a fresh import.

### 4. Run the six SQL analyses

```powershell
python run_queries.py
```

The script executes the six queries in `analysis.sql` and prints their results in the terminal.

To save a text copy of the results while also displaying them, run:

```powershell
python run_queries.py | Tee-Object -FilePath analysis_results.txt
```

### 5. Open the Excel dashboard

Open `Retail_Analysis_Final.xlsx` in Microsoft Excel to review the PivotTables, charts, and business recommendations.

## Dashboard

![Retail Sales and Profitability Dashboard](screenshots/dashboard.png)

## SQL Query Output

Add a screenshot of the terminal after running `python run_queries.py` and save it as `screenshots/sql-query-results.png`.

![SQL query results](screenshots/sql-query-results.png)

## Author

**Lavkush Vashistha**

- [GitHub](https://github.com/lavkush2336)
- [LinkedIn](https://linkedin.com/in/lavkushvashistha)
