import sqlite3
from pathlib import Path

import pandas as pd

con = sqlite3.connect("output/shop.db")
for block in Path("sql/queries.sql").read_text().split("-- ")[1:]:
    title, query = block.split("\n", 1)
    print(f"\n== {title} ==")
    print(pd.read_sql(query, con).to_string(index=False))
con.close()
