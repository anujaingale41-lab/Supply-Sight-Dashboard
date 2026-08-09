import pandas as pd
import requests
import os

#API URL
URL="https://dummyjson.com/products"

#Fetch data
response = requests.get(URL)

#Convert to JSON
data=response.json()

#Extract products
products=data['products']

#Convert to dataframe
products_df = pd.DataFrame(products)

#Create bronze folder path
bronze_path="data/bronze"
os.makedirs(bronze_path, exist_ok=True)

#Save raw data
products_df.to_csv(
    f"{bronze_path}/products.csv",
    index=False
)

print("Raw product data saved successfully")
