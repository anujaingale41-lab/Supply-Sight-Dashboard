import pandas as pd
import numpy as np
import os
from datetime import datetime,timedelta

#Load cleaned products
products_path = "data/silver/products_clean.csv"

products_df = pd.read_csv(products_path)

#Number of synthetic orders
num_orders=10000

#Regions
regions =[
    'North',
    'South',
    'East',
    'West'
]

#Order status
order_status=[
    'Delivered',
    'In Transit',
    'Cancelled',
    'Returned'
]

orders=[]
for i in range(num_orders):
    #Random product
    product=products_df.sample(1).iloc[0]

    #Random order table
    order_date = datetime(2025,1,1)+timedelta(
        days=np.random.randint(0,365),
        hours=np.random.randint(0,24),
        minutes=np.random.randint(0,60)
    )

    #Quantity purchased
    quantity=np.random.randint(1,9)

    #Discount
    discount=round(np.random.uniform(0.0,0.30),2)

    #Shipping cost
    shipping_cost= round(np.random.uniform(50,500),2)

    #delivery days
    delivery_days=np.random.randint(1,10)

    #Revenue
    revenue=round(product['price']*quantity*
                  (1-discount),2)
    
    #Profit
    profit=round(revenue-
                 (product['cost_price']*quantity)
                 -shipping_cost,2)
    
    orders.append([
        i+1,
        order_date,
        product['id'],
        product['title'],
        product['category'],
        product['brand'],
        quantity,
        product['price'],
        discount,
        shipping_cost,
        delivery_days,
        revenue,
        profit,
        np.random.choice(regions),
        np.random.choice(order_status)
    ])

#Create dataframe
orders_df = pd.DataFrame(
    orders,
    columns=[
        'order_id',
        'order_date',
        'product_id',
        'product_name',
        'category',
        'brand',
        'quantity',
        'unit_price',
        'discount',
        'shipping_cost',
        'delivery_days',
        'revenue',
        'profit',
        'region',
        'order_status'
    ]
)

#Create gold folder
gold_path='data/gold'
os.makedirs(gold_path,exist_ok=True)

#Save orders table
orders_df.to_csv(
    f"{gold_path}/orders_facts.csv",
    index=False
)

print("Orders saved successfully")