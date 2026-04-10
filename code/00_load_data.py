"""
00_load_data.py
Sanity check: load both datasets and print summary stats.
If this runs clean, the environment is ready for tomorrow.
"""

import pandas as pd

# Load data centers
dc = pd.read_csv("data/im3_data_centers_us.csv")
print(f"Data centers loaded: {len(dc)} rows")
print(f"  Unique IDs: {dc['id'].nunique()}")
print(f"  Rows with operator: {dc['operator'].notna().sum()}")
print(f"  Rows with sqft: {dc['sqft'].notna().sum()}")
print()
print("Top 10 states by data center count:")
print(dc.groupby('state').size().sort_values(ascending=False).head(10))
print()

# Load SVI
svi = pd.read_csv("data/cdc_svi_2022_county_slim.csv")
print(f"SVI loaded: {len(svi)} counties, {len(svi.columns)} columns")
print(f"  Overall SVI percentile (RPL_THEMES) range: {svi['RPL_THEMES'].min():.3f} to {svi['RPL_THEMES'].max():.3f}")
print(f"  Mean overall SVI percentile: {svi['RPL_THEMES'].mean():.3f}")
print()
print("If you see all this, the environment is ready.")
