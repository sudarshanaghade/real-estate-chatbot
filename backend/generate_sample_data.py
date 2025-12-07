import pandas as pd
import numpy as np

# Generate sample real estate data
np.random.seed(42)

areas = ['Wakad', 'Aundh', 'Ambegaon Budruk', 'Akurdi', 'Hinjewadi', 'Kothrud', 'Pimple Saudagar']
years = list(range(2020, 2025))

data = []
for area in areas:
    base_price = np.random.randint(5000, 15000)
    base_demand = np.random.randint(50, 100)
    for year in years:
        # Simulate price growth and demand changes
        price_multiplier = 1 + (year - 2020) * 0.1 + np.random.uniform(-0.05, 0.05)
        demand_multiplier = 1 + (year - 2020) * 0.05 + np.random.uniform(-0.1, 0.1)

        price = int(base_price * price_multiplier)
        demand = int(base_demand * demand_multiplier)
        size = np.random.randint(500, 2000)  # sq ft

        data.append({
            'Year': year,
            'Area': area,
            'Price_per_sqft': price,
            'Demand_Index': demand,
            'Avg_Size_sqft': size
        })

df = pd.DataFrame(data)
df.to_excel('sample_data.xlsx', index=False)
print("Sample data generated and saved to sample_data.xlsx")