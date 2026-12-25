"""Create synthetic e-commerce orders containing deliberate quality problems."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(7)
PRODUCTS = {"Phone": ("Electronics", 15000), "Headphones": ("Electronics", 2000),
            "Chair": ("Furniture", 4500), "Desk": ("Furniture", 7000),
            "T-Shirt": ("Clothing", 600), "Shoes": ("Clothing", 2500)}
CITIES = ["Chennai", "Bengaluru", "Mumbai", "Delhi", "Hyderabad"]

rows = []
for i in range(1, 5501):
    name = random.choice(list(PRODUCTS))
    category, price = PRODUCTS[name]
    customer = random.randint(1, 800)
    rows.append({"order_id": i, "order_date": str(date(2025, 10, 1) + timedelta(random.randrange(365))),
                 "customer_id": customer, "city": CITIES[customer % 5], "product": name,
                 "category": category, "quantity": random.randint(1, 5), "unit_price": price,
                 "status": random.choice(["Delivered"] * 8 + ["Cancelled", "Returned"])})

bad = random.sample(rows, 250)
for r in bad[:60]:
    r["city"] = f"  {r['city'].upper()} "
for r in bad[60:110]:
    r["quantity"] = -1
for r in bad[110:160]:
    r["order_date"] = "not available"
for r in bad[160:210]:
    r["unit_price"] = ""
for r in bad[210:]:
    r["customer_id"] = ""
rows += [dict(r) for r in random.sample(rows, 100)]

Path("data").mkdir(exist_ok=True)
with open("data/orders_raw.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(f"Generated {len(rows)} rows")
