import pandas as pd
import os

#Read raw data
raw_path="data/bronze/products.csv"

products_df = pd.read_csv(raw_path)

#Standardize column names
products_df.columns = (
    products_df.columns.str.lower()
    .str.replace(" ","_")
)

#Select important business columns
products_clean = products_df[[
    'id',
    'title',
    'category',
    'brand',
    'price',
    'stock',
    'rating',
    'discountpercentage'
]].copy()

#Create simulated cost price
products_clean['cost_price']=(
    products_clean['price']*0.65
).round(2)

#Create profit margin
products_clean['profit_margin']=(
    (
        products_clean['price'] - products_clean['cost_price']
    )/products_clean['price']*100
).round(2)

#Create inventory value
products_clean['inventory_value']=(
    products_clean['stock']*products_clean['cost_price']
).round(2)

#Stock risk classification
products_clean['stock_risk']=products_clean['stock'].apply(
    lambda x:
    'Low Stock' if x < 20 
    else 'Medium Stock' if x<50
    else 'Healthy'
)

#Price segementation
products_clean['price_segment']=products_clean['price'].apply(
    lambda X:
    'Budget' if X < 50 
    else 'Mid-Range' if X < 200
    else 'Premium'
)

#Create silver folder
silver_path='data/silver'
os.makedirs(silver_path,exist_ok=True)

#Save cleaned data
products_clean.to_csv(
    f"{silver_path}/products_clean.csv",
    index=False
)

print("Cleaned Data saved successfully")