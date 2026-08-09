import pandas as pd
import os

#Create data range
date_range = pd.date_range(
    start='2025-01-01',
    end='2025-12-31'
)

#Create dataframe
dim_date=pd.DataFrame({
    'date': date_range
})

#Date attributes
dim_date['year']=dim_date['date'].dt.year
dim_date['month']=dim_date['date'].dt.month
dim_date['month_name']=dim_date['date'].dt.strftime('%B')

dim_date['quarter']=(
    'Q' + dim_date['date'].dt.quarter.astype(str)
)

dim_date['day']=dim_date['date'].dt.day

dim_date['day_name']=dim_date['date'].dt.strftime('%A')

dim_date['week_number']=(dim_date['date'].dt.isocalendar().week)

dim_date['is_weekend']=dim_date['day_name'].isin(['Saturday','Sunday'])

#Create gold folder
gold_path = "data/gold"
os.makedirs(gold_path, exist_ok=True)

#Save date dimension
dim_date.to_csv(
    f"{gold_path}/dim_date.csv",
    index=False
)

print("Date dimension created successfully")
