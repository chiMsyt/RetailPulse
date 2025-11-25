import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import random
from datetime import datetime, timedelta

# Setup
os.makedirs("output_reports", exist_ok=True)

print("--- 🛒 RetailPulse EDA Tool Starting ---")

# --- HELPER FUNCTIONS FOR RANDOM DATA ---
def get_random_date():
    # Generates a random date in 2023/2024 with occasional bad formats
    start = datetime(2023, 1, 1)
    end = datetime(2024, 1, 1)
    delta = end - start
    random_days = random.randrange(delta.days)
    date_obj = start + timedelta(days=random_days)
    
    # 10% chance of returning a bad/messy format or NaN to test cleaning logic
    chance = random.random()
    if chance < 0.05: return np.nan
    if chance < 0.10: return "Invalid-Date-Entry"
    return date_obj.strftime("%Y-%m-%d")

products_list = [
    ('iPhone 14 Pro', 999.99, 'Electronics'), ('Samsung Galaxy S23', 850.00, 'Electronics'),
    ('MacBook Air', 1100.00, 'Electronics'), ('Dell XPS 15', 1400.00, 'Electronics'),
    ('Nike Air Max', 120.00, 'Apparel'), ('Adidas UltraBoost', 140.00, 'Apparel'),
    ('Levi Denim Jeans', 60.00, 'Apparel'), ('Leather Jacket', 250.00, 'Apparel'),
    ('Sony Headphones', 150.00, 'Electronics'), ('Cotton Hoodie', 45.00, 'Apparel')
]

# 1. GENERATE DYNAMIC MOCK DATA
print("Step 1: Generating random dataset...")
data_rows = []
for i in range(1001, 1201): # Generate 200 rows
    prod = random.choice(products_list)
    
    # Add some noise to product names (simulating bad user entry)
    p_name = prod[0].lower() if random.random() < 0.3 else prod[0]
    
    # Add noise to sales amount
    amount = prod[1]
    if random.random() < 0.05: amount = 0 # Error in data
    
    data_rows.append({
        'TransactionID': i,
        'Date': get_random_date(),
        'Product_Description': p_name,
        'Sales_Amount': amount
    })

df = pd.DataFrame(data_rows)
print(f" -> Raw Data Loaded ({len(df)} rows).")

# 2. DATA CLEANING
# Fix Date Formats
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date']) # Remove rows with impossible dates

# Categorize Unstructured Data
def categorize_product(desc):
    desc = str(desc).lower()
    # Fixed the syntax error here:
    if any(x in desc for x in ['iphone', 'samsung', 'macbook', 'dell', 'laptop', 'phone', 'sony']):
        return 'Electronics'
    elif any(x in desc for x in ['nike', 'adidas', 'jacket', 'jeans', 'hoodie']):
        return 'Apparel'
    else:
        return 'Other'

df['Category'] = df['Product_Description'].apply(categorize_product)
print("Step 2: Data Cleaned & Categorized successfully.")

# 3. ANALYSIS & VISUALIZATION
category_sales = df.groupby('Category')['Sales_Amount'].sum()

# Generate Chart
plt.figure(figsize=(10, 6))
colors = ['#4CAF50', '#2196F3', '#FFC107']
try:
    category_sales.plot(kind='bar', color=colors, edgecolor='black')
except:
    category_sales.plot(kind='bar', edgecolor='black') # Fallback if colors don't match length

plt.title('Total Sales Volume by Category', fontsize=14)
plt.xlabel('Category', fontsize=12)
plt.ylabel('Revenue ($)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

# Save Outputs
plt.savefig('output_reports/sales_visualization.png')
df.to_csv('output_reports/cleaned_retail_data.csv', index=False)

print("\n✅ SUCCESS: Project Complete.")
print("1. Cleaned data exported to 'output_reports/cleaned_retail_data.csv'")
print("2. Visualization saved to 'output_reports/sales_visualization.png'")