import pandas as pd

# Paths
raw_path = r"C:\Users\Admin\Desktop\Churn Analysis\data\raw\customers.csv"
processed_path = r"C:\Users\Admin\Desktop\Churn Analysis\data\processed\processed_customers.csv"


# Load raw data
df = pd.read_csv(raw_path)

# Convert dates
df['signup_date'] = pd.to_datetime(df['signup_date'])
df['last_purchase_date'] = pd.to_datetime(df['last_purchase_date'])

# Fill missing values
df['total_purchases'] = df['total_purchases'].fillna(0)
df['avg_order_value'] = df['avg_order_value'].fillna(df['avg_order_value'].mean())

# Save processed data
df.to_csv(processed_path, index=False)

# Print confirmation and sample
print("Data cleaned and saved!")
print(df.head())
