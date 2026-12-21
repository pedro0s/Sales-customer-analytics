# Sales & Customer Analytics

An end-to-end Business Intelligence portfolio project demonstrating how transactional sales data can be prepared, queried, analyzed, and translated into business insights.

> **Data transparency:** The included dataset is synthetic and generated for demonstration and learning. It does not represent a real company or actual customer records.

## Business questions
- How do revenue and profit evolve month by month?
- Which product categories contribute most to revenue and profit?
- Which regions perform best?
- What is the average order value and overall profit margin?
- Who are the highest-value customers?
- How does revenue differ by sales channel?

## Tech stack
- Python (Pandas, Matplotlib)
- SQL (SQLite-compatible queries)
- CSV data
- Power BI-ready aggregated outputs

## Repository structure
```text
sales-customer-analytics/
├── data/
│   └── sales_data.csv
├── outputs/
│   ├── kpi_summary.csv
│   ├── monthly_performance.csv
│   ├── category_performance.csv
│   ├── regional_performance.csv
│   ├── customer_summary.csv
│   └── *.png
├── sql/
│   ├── schema.sql
│   └── business_queries.sql
├── src/
│   └── analysis.py
├── requirements.txt
└── README.md
```

## Run locally
1. Create and activate a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the analysis:
   ```bash
   python src/analysis.py
   ```
4. Review the generated tables and charts in `outputs/`.

## KPI definitions
- **Revenue:** Sum of order-level net sales after discounts.
- **Profit:** Revenue minus estimated product cost.
- **Profit margin:** Total profit divided by total revenue.
- **Average order value (AOV):** Total revenue divided by distinct orders.
- **Units sold:** Sum of quantities.

## Power BI dashboard suggestion
Import `data/sales_data.csv` and build a one-page dashboard with:
- KPI cards: Revenue, Profit, Profit Margin, Orders, Customers, AOV.
- Monthly trend: Revenue and Profit.
- Bar chart: Revenue by Category.
- Bar chart: Profit by Region.
- Slicers: Date, Region, Channel, Category, Customer Segment.

## Notes and limitations
This is a portfolio demonstration using synthetic data. Cost values are simulated estimates, and customer tiers are illustrative segments rather than validated business classifications. Do not present the sample figures as real commercial performance.

## Author
Mohamed Amin Souaii  
GitHub: https://github.com/pedro0s
