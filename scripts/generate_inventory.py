import pandas as pd
import numpy as np
import os

import pandas as pd
import numpy as np
import os

# Load cleaned products
products_path = "data/silver/products_clean.csv"

products_df = pd.read_csv(products_path)

# Warehouses
warehouses = [
    "Mumbai Hub",
    "Delhi Hub",
    "Bangalore Hub",
    "Hyderabad Hub",
    "Pune Hub"
]

# Suppliers
suppliers = [
    "Global Traders",
    "Prime Supply Co",
    "NextGen Wholesale",
    "Urban Distributors",
    "Vertex Supply Chain"
]

inventory = []

for _, product in products_df.iterrows():

    current_stock = np.random.randint(20, 500)

    reorder_point = np.random.randint(30, 100)

    supplier_lead_time = np.random.randint(2, 15)

    holding_cost = round(
        np.random.uniform(2, 20),
        2
    )

    inventory_value = round(
        current_stock
        * product['cost_price'],
        2
    )

    # Inventory status
    if current_stock < reorder_point:
        inventory_status = "Reorder Needed"

    elif current_stock < reorder_point * 1.5:
        inventory_status = "Low Buffer"

    else:
        inventory_status = "Healthy"

    inventory.append([
        product['id'],
        product['title'],
        product['category'],
        np.random.choice(warehouses),
        np.random.choice(suppliers),
        current_stock,
        reorder_point,
        supplier_lead_time,
        holding_cost,
        inventory_value,
        inventory_status
    ])

# Create DataFrame
inventory_df = pd.DataFrame(
    inventory,
    columns=[
        'product_id',
        'product_name',
        'category',
        'warehouse',
        'supplier',
        'current_stock',
        'reorder_point',
        'supplier_lead_time',
        'holding_cost_per_unit',
        'inventory_value',
        'inventory_status'
    ]
)

# Create gold folder
gold_path = "data/gold"

os.makedirs(gold_path, exist_ok=True)

# Save inventory table
inventory_df.to_csv(
    f"{gold_path}/inventory_fact.csv",
    index=False
)

print("Inventory fact table generated successfully!")