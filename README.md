\# Retail Sales \& Profitability Analysis



An end-to-end retail business analytics project using SQL, SQLite and Microsoft Excel to evaluate sales performance, profitability, regional trends, product performance and discount effectiveness.



\## Project Overview



This project analyses 10,194 transaction records from the public Sample Superstore educational dataset.



The objective is to transform raw retail transaction data into actionable business insights that can support pricing, discount and product-level decisions.



\## Tech Stack



\- SQL (SQLite)

\- Python 3

\- Microsoft Excel

\- Excel PivotTables and PivotCharts

\- Git and GitHub



\## Business Questions



1\. What are the overall sales, profit and profit margin?

2\. Which geographical regions contribute the most profit?

3\. Which product categories and sub-categories generate losses?

4\. How do customer segments perform?

5\. How are discount levels associated with profitability?

6\. How do monthly sales and profit vary over time?



\## Project Workflow



1\. Imported and processed the CSV dataset using Python.

2\. Standardized date and numerical fields.

3\. Created a SQLite database containing 10,194 transaction records.

4\. Developed SQL queries for business performance analysis.

5\. Built Excel PivotTables and charts for regional, product and discount analysis.

6\. Derived business recommendations from the results.



\## Key Findings



\### 1. Discount and Profitability



\- No-discount transactions generated approximately 326,718.59 in profit.

\- High-discount transactions generated a loss of approximately 100,029.73.

\- Medium-discount transactions also recorded negative profitability.



\*\*Recommendation:\*\* Review discount approval policies and evaluate the profitability of heavily discounted orders.



\### 2. Regional Profitability



\- The West region generated approximately 110,798.82 in profit.

\- The Central region generated approximately 39,865.31 in profit.

\- Central's profit margin was approximately 7.92%, compared with 14.98% in the West.



\*\*Recommendation:\*\* Investigate regional pricing, discount practices and product mix.



\### 3. Product-Level Profitability



\- Tables generated approximately 208,020.18 in sales but recorded a loss of 17,753.21.

\- Bookcases and Supplies also recorded negative profits.



\*\*Recommendation:\*\* Review pricing, costs and discount strategies for loss-making product sub-categories.



\## Project Structure



```text

Retail-Sales-Analysis/

├── screenshots/

│   └── dashboard.png

├── load\_data.py

├── run\_queries.py

├── analysis.sql

├── Retail\_Analysis\_Final.xlsx

└── README.md

```



The raw dataset and SQLite database are excluded from version control.



\## How to Run



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR\_USERNAME/retail-sales-profitability-analysis.git

cd retail-sales-profitability-analysis

```



\### 2. Download the dataset



Download the Sample Superstore dataset from:



https://public.tableau.com/app/resources/sample-data



Place the transaction CSV in:



```text

data/Sample - Superstore.csv

```



\### 3. Create the SQLite database



```bash

python load\_data.py

```



\### 4. Execute the SQL analyses



```bash

python run\_queries.py

```



\### 5. Explore the Excel dashboard



Open `Retail\_Analysis\_Final.xlsx` to explore the PivotTables, profitability charts and business recommendations.



\## Dashboard



!\[Retail Sales and Profitability Dashboard](screenshots/dashboard.png)



\## Dataset Information



Source: Tableau Sample Superstore educational dataset.



The dataset is used for demonstration and analytical practice. The findings do not represent actual business operations or financial results.



\## Author



Lavkush Vashistha



\[GitHub](https://github.com/lavkush2336)

