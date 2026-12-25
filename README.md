# E-Commerce Data Engineering Pipeline

An ETL pipeline that cleans, transforms and loads 5,000+ synthetic e-commerce records into SQL tables.

## Technologies
Python, Pandas, SQL (SQLite), ETL

## Features
- Removes duplicate records
- Standardises city names and fills missing prices
- Rejects invalid rows and records the reason
- Loads `customers`, `products` and `orders` tables
- 13 SQL queries for analysis and data-quality checks
- Confirms that row counts reconcile after loading

## How to Run
```bash
pip install -r requirements.txt
python generate_data.py
python etl.py
python run_queries.py
```

## Result
- Raw records: 5,600
- Duplicates removed: 100
- Invalid rows rejected: 140
- Records loaded: 5,360
