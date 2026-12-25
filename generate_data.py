import pandas as pd
import numpy as np
import random

# Generate 1000 records of synthetic sales data
np.random.seed(42)
n_samples = 1000

data = {
    'competitor_price': np.random.uniform(50, 150, n_samples), # Competitor ranges $50-$150
    'seasonality': np.random.choice([0, 1, 2], n_samples),     # 0: Low, 1: Normal, 2: Peak
    'holiday': np.random.choice([0, 1], n_samples, p=[0.9, 0.1]), # 1 = Holiday
    'our_price': np.random.uniform(40, 160, n_samples)         # Random historic prices
}

df = pd.DataFrame(data)

# Logic to simulate Demand (Quantity Sold):
# - Higher Price -> Lower Demand
# - Higher Competitor Price -> Higher Demand
# - Peak Season -> Higher Demand
def simulate_demand(row):
    base_demand = 100
    price_sensitivity = -0.8 * row['our_price'] # Price negatively affects demand
    comp_influence = 0.5 * row['competitor_price'] # Competitor price positively affects demand
    season_effect = row['seasonality'] * 20
    holiday_effect = row['holiday'] * 30
    noise = np.random.normal(0, 5) # Random variation
    
    q = base_demand + price_sensitivity + comp_influence + season_effect + holiday_effect + noise
    return max(0, int(q)) # Ensure demand is not negative

df['quantity_sold'] = df.apply(simulate_demand, axis=1)

# Save to CSV (In final project, we can load this into MySQL)
df.to_csv('sales_data.csv', index=False)
print("Data generated and saved to sales_data.csv")
