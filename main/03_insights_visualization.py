import pandas as pd
import matplotlib.pyplot as plt
import os

# Detect paths relative to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
processed_path = os.path.join(BASE_DIR, "..", "data", "processed", "processed_customers.csv")
dashboard_path = os.path.join(BASE_DIR, "..", "dashboards", "churn_dashboard.png")

# Load processed data
if not os.path.exists(processed_path):
    raise FileNotFoundError(f"{processed_path} not found. Please run 01_data_cleaning.py first.")
df = pd.read_csv(processed_path)

# Segment distribution
segment_counts = df['segment'].value_counts()

# Pie chart
plt.figure(figsize=(6,6))
plt.pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%', startangle=140)
plt.title("Customer Segments by Churn Risk")
plt.savefig(dashboard_path)
plt.show()

print(f"Dashboard saved at {dashboard_path}")
