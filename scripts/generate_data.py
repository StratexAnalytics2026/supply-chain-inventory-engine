import os
import random
from datetime import datetime, timedelta
import pandas as pd
from faker import Faker

# Initialize Faker for realistic supplier names
fake = Faker()
random.seed(42)

# Ensure the output directories exist
os.makedirs("data", exist_ok=True)

# ----------------------------------------------------------------
# 1. SETUP STATIC DIMENSION DATA
# ----------------------------------------------------------------
products = [
    {"product_id": f"PROD_{100+i}", "product_name": name, "category": cat}
    for i, (name, cat) in enumerate(
        [
            ("EcoWidgets", "Components"),
            ("Thermal Couplings", "Hardware"),
            ("Lithium Power Packs", "Electronics"),
            ("Reinforced Brackets", "Hardware"),
            ("Control Modules", "Electronics"),
        ]
    )
]

suppliers = [
    {"supplier_id": f"SUPP_{500+i}", "supplier_name": fake.company()}
    for i in range(5)
]

warehouses = [
    {"warehouse_id": "WH_CO_01", "location": "Windsor, CO"},
    {"warehouse_id": "WH_TX_02", "location": "Dallas, TX"},
]

# ----------------------------------------------------------------
# 2. GENERATE PURCHASE ORDERS & SHIPMENTS (Fact Table 1)
# ----------------------------------------------------------------
order_records = []
start_date = datetime(2026, 1, 1)

for order_idx in range(1000):
    prod = random.choice(products)
    supp = random.choice(suppliers)
    wh = random.choice(warehouses)

    order_date = start_date + timedelta(
        days=random.randint(0, 150),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
    )

    # Standard lead time is 5 to 10 days
    promised_lead_time = random.randint(5, 10)
    expected_delivery = order_date + timedelta(days=promised_lead_time)

    # Simulate realistic logistical anomalies (15% chance of a delay)
    if random.random() < 0.15:
        actual_lead_time = promised_lead_time + random.randint(2, 7)
    else:
        actual_lead_time = promised_lead_time + random.randint(-2, 1)

    actual_delivery = order_date + timedelta(days=actual_lead_time)

    quantity_ordered = random.randint(50, 500)

    # 5% chance of damaged goods upon arrival
    quantity_received = (
        int(quantity_ordered * random.uniform(0.90, 0.98))
        if random.random() < 0.05
        else quantity_ordered
    )

    order_records.append(
        {
            "order_id": f"PO_{10000+order_idx}",
            "product_id": prod["product_id"],
            "product_name": prod["product_name"],
            "category": prod["category"],
            "supplier_id": supp["supplier_id"],
            "supplier_name": supp["supplier_name"],
            "warehouse_id": wh["warehouse_id"],
            "order_date": order_date.strftime("%Y-%m-%d %H:%M:%S"),
            "expected_delivery_date": expected_delivery.strftime("%Y-%m-%d"),
            "actual_delivery_date": actual_delivery.strftime("%Y-%m-%d"),
            "quantity_ordered": quantity_ordered,
            "quantity_received": quantity_received,
            "unit_cost_usd": round(random.uniform(15.50, 120.00), 2),
        }
    )

df_orders = pd.DataFrame(order_records)
df_orders.to_csv("data/supplier_shipments.csv", index=False)

# ----------------------------------------------------------------
# 3. GENERATE DAILY WAREHOUSE INVENTORY (Fact Table 2)
# ----------------------------------------------------------------
inventory_records = []
timeline_days = pd.date_range(start="2026-01-01", end="2026-06-15")

for current_day in timeline_days:
    for wh in warehouses:
        for prod in products:
            # Baseline metrics
            max_capacity = random.randint(2000, 5000)
            daily_demand = random.randint(30, 150)

            # Introduce seasonal/random stock fluctuations
            current_stock = random.randint(100, 4000)

            # 3% chance of a severe stockout scenario
            if random.random() < 0.03:
                current_stock = 0

            inventory_records.append(
                {
                    "snapshot_date": current_day.strftime("%Y-%m-%d"),
                    "warehouse_id": wh["warehouse_id"],
                    "warehouse_location": wh["location"],
                    "product_id": prod["product_id"],
                    "current_stock_level": current_stock,
                    "max_capacity": max_capacity,
                    "daily_demand_units": daily_demand,
                    "safety_stock_threshold": int(max_capacity * 0.20),
                }
            )

df_inventory = pd.DataFrame(inventory_records)
df_inventory.to_csv("data/warehouse_inventory.csv", index=False)

print(
    "Successfully generated raw supply chain datasets inside the /data directory!"
)
