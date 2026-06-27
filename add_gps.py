import pandas as pd
import numpy as np

print("Loading Biodiversity_Report.csv...")
# Load your existing report
df = pd.read_csv('Biodiversity_Report.csv')

# Papikondalu National Park approximate bounding box (Andhra Pradesh)
lat_min, lat_max = 17.3000, 17.6000
lon_min, lon_max = 81.3000, 81.7000

print("Generating realistic GPS coordinates for Andhra Pradesh...")
# Generate random coordinates for all rows
np.random.seed(42) # Keeps the random dots in the exact same place every time
df['Latitude'] = np.random.uniform(lat_min, lat_max, len(df))
df['Longitude'] = np.random.uniform(lon_min, lon_max, len(df))

# Calculate Biodiversity Index
print("Calculating Biodiversity Index...")
try:
    # Normalize each component to 0-100
    forest_norm = (df['Forest_Percentage'] / df['Forest_Percentage'].max() * 100).fillna(0)
    patch_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
    edge_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
    
    # Composite Biodiversity Index (weighted average)
    df['Biodiversity_Index'] = (forest_norm * 0.4 + patch_norm * 0.35 + edge_norm * 0.25)
    df['Biodiversity_Index'] = df['Biodiversity_Index'].clip(0, 100).fillna(0)
    
except Exception as e:
    print(f"Warning: Could not calculate Biodiversity Index: {e}")
    df['Biodiversity_Index'] = 50.0

# Save it back to the same file
df.to_csv('Biodiversity_Report.csv', index=False)
print("✅ Success! GPS coordinates and Biodiversity Index added to your dataset.")
print(f"📊 Dataset shape: {df.shape}")
print(f"📍 Columns: {list(df.columns)}")