# E-Commerce Data Engineering Pipeline

ETL pipeline that cleans 5,000+ synthetic e-commerce records and loads them into SQL tables.

**Tech:** Python, Pandas, SQL (SQLite), ETL

## Features
- Removes duplicates, standardises city names, fills missing prices
- Rejects invalid rows with a reason (`output/rejected_rows.csv`)
- Loads `customers`, `products` and `orders` tables with constraints
- 13 SQL queries, including data-quality checks
- Reconciles extracted and loaded row counts

## Run
```bash
pip install -r requirements.txt
python generate_data.py
python etl.py
python run_queries.py
```
