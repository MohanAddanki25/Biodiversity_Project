import pandas as pd
import numpy as np

print("Loading dataset for Calibration...")
df = pd.read_csv('Biodiversity_Report.csv')

print("Applying advanced calibration logic...")

# The new, realistic ecological math based on scientific thresholds
def recalculate_risk(patches, forest_pct):
    """
    Enhanced risk calculation using multiple factors
    - Higher patches = more fragmentation = higher risk
    - Lower forest percentage = higher risk
    """
    # Risk score from 0-100
    fragmentation_risk = (patches / 30) * 100  # Normalize by max expected patches
    deforestation_risk = (100 - forest_pct)     # Inverse of forest percentage
    
    # Weighted combination
    combined_risk = (fragmentation_risk * 0.6 + deforestation_risk * 0.4)
    combined_risk = min(combined_risk, 100)  # Cap at 100
    
    # Thresholds: 0-30 = Low, 30-60 = Medium, 60-100 = High
    if combined_risk < 30:
        return 'Low'
    elif combined_risk < 60:
        return 'Medium'
    else:
        return 'High'

# Apply the enhanced calibration
df['Fragmentation_Risk'] = df.apply(
    lambda row: recalculate_risk(row['Patch_Count'], row['Forest_Percentage']), 
    axis=1
)

print("Risk Distribution After Calibration:")
print(df['Fragmentation_Risk'].value_counts())
print()

# Add Risk Score for additional insights
df['Risk_Score'] = (df['Patch_Count'] / 30 * 100 * 0.6 + 
                    (100 - df['Forest_Percentage']) * 0.4).clip(0, 100)

df.to_csv('Biodiversity_Report.csv', index=False)
print("✅ Success! Your database has been calibrated with advanced risk assessment.")
print(f"📊 Dataset now includes: {list(df.columns)}")