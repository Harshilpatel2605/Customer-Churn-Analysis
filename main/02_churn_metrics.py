import pandas as pd
import os
from datetime import datetime, timedelta

# Detect paths relative to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
processed_path = os.path.join(BASE_DIR, "..", "data", "processed", "processed_customers.csv")

# Load processed data
if not os.path.exists(processed_path):
    raise FileNotFoundError(f"{processed_path} not found. Please run 01_data_cleaning.py first.")
df = pd.read_csv(processed_path)
df['last_purchase_date'] = pd.to_datetime(df['last_purchase_date'])

# Define churn: no purchase in last 60 days
cutoff_date = datetime.today() - timedelta(days=60)
df['churned'] = df['last_purchase_date'] < cutoff_date

# Customer segments
df['segment'] = 'Low-Risk'
df.loc[df['churned'], 'segment'] = 'High-Risk'
df.loc[(~df['churned']) & (df['total_purchases'] <= 3), 'segment'] = 'Medium-Risk'

# Save updated CSV with segment column
df.to_csv(processed_path, index=False)
print("Processed data with 'segment' column saved!")

# Summary metrics
summary = df.groupby('segment').agg({'customer_id':'count'}).reset_index()
summary.rename(columns={'customer_id':'count'}, inplace=True)
print("\nChurn analysis summary:")
print(summary)
