"""Extract CSV, transform with Pandas, load into SQLite."""
import sqlite3
from pathlib import Path

import pandas as pd


def extract(path="data/orders_raw.csv"):
    return pd.read_csv(path)


def transform(raw):
    df = raw.drop_duplicates().copy()
    df["city"] = df.city.str.strip().str.title()
    df["order_date"] = pd.to_datetime(df.order_date, format="%Y-%m-%d", errors="coerce")

    # Missing price: take it from other orders of the same product
    df["unit_price"] = df.unit_price.fillna(df.groupby("product").unit_price.transform("median"))

    df["reason"] = ""
    df.loc[df.customer_id.isna(), "reason"] = "Missing customer"
    df.loc[df.order_date.isna(), "reason"] = "Invalid date"
    df.loc[df.quantity <= 0, "reason"] = "Invalid quantity"
    rejected = df[df.reason != ""]
    clean = df[df.reason == ""].drop(columns="reason").copy()

    clean["customer_id"] = clean.customer_id.astype(int)
    clean["order_date"] = clean.order_date.dt.strftime("%Y-%m-%d")
    clean["amount"] = clean.quantity * clean.unit_price
    return clean, rejected


def load(clean, db="output/shop.db"):
    Path(db).parent.mkdir(exist_ok=True)
    Path(db).unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(Path("sql/schema.sql").read_text())
    with con:
        clean[["customer_id", "city"]].drop_duplicates("customer_id").to_sql(
            "customers", con, if_exists="append", index=False)
        clean[["product", "category"]].drop_duplicates().to_sql(
            "products", con, if_exists="append", index=False)
        clean.drop(columns=["city", "category"]).to_sql("orders", con, if_exists="append", index=False)
    loaded = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    con.close()
    return loaded


if __name__ == "__main__":
    raw = extract()
    clean, rejected = transform(raw)
    loaded = load(clean)
    rejected.to_csv("output/rejected_rows.csv", index=False)
    duplicates = int(raw.duplicated().sum())
    assert loaded + len(rejected) + duplicates == len(raw), "Row counts do not reconcile"
    print(f"Extracted: {len(raw)} | Duplicates: {duplicates} | Rejected: {len(rejected)} | Loaded: {loaded}")
