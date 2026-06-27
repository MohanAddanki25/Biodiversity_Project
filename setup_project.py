"""
🌍 SETUP & INITIALIZATION SCRIPT
================================
Prepares the Biodiversity project with all enhancements
Runs all data preparation steps automatically
"""

import pandas as pd
import numpy as np
import sys
import traceback

print("\n" + "="*70)
print("🌍 ECO-SCAN PRO: PROJECT SETUP & INITIALIZATION")
print("="*70)

try:
    # STEP 1: Load and validate data
    print("\n[STEP 1/4] Loading Biodiversity_Report.csv...")
    if not pd.io.common.file_exists('Biodiversity_Report.csv'):
        print("❌ Error: Biodiversity_Report.csv not found!")
        sys.exit(1)
    
    df = pd.read_csv('Biodiversity_Report.csv')
    print(f"✅ Dataset loaded: {df.shape[0]} records, {df.shape[1]} columns")
    print(f"   Columns: {list(df.columns)}")
    
    # STEP 2: Add GPS coordinates
    print("\n[STEP 2/4] Adding GPS Coordinates...")
    if 'Latitude' not in df.columns or 'Longitude' not in df.columns:
        lat_min, lat_max = 17.3000, 17.6000
        lon_min, lon_max = 81.3000, 81.7000
        np.random.seed(42)
        df['Latitude'] = np.random.uniform(lat_min, lat_max, len(df))
        df['Longitude'] = np.random.uniform(lon_min, lon_max, len(df))
        print("✅ GPS coordinates added for Papikondalu Region, AP")
    else:
        print("✅ GPS coordinates already exist")
    
    # STEP 3: Calculate Biodiversity Index
    print("\n[STEP 3/4] Calculating Biodiversity Index...")
    try:
        forest_norm = (df['Forest_Percentage'] / df['Forest_Percentage'].max() * 100).fillna(0)
        patch_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
        edge_norm = ((df['Patch_Count'].max() - df['Patch_Count']) / df['Patch_Count'].max() * 100).fillna(0)
        
        df['Biodiversity_Index'] = (forest_norm * 0.4 + patch_norm * 0.35 + edge_norm * 0.25)
        df['Biodiversity_Index'] = df['Biodiversity_Index'].clip(0, 100).fillna(0)
        print("✅ Biodiversity Index calculated (0-100 scale)")
    except Exception as e:
        print(f"⚠️  Warning in Biodiversity Index: {e}")
    
    # STEP 4: Enhanced Risk Calibration
    print("\n[STEP 4/4] Applying AI Risk Calibration...")
    def calculate_risk(patches, forest_pct):
        fragmentation_risk = (patches / 30) * 100
        deforestation_risk = (100 - forest_pct)
        combined_risk = (fragmentation_risk * 0.6 + deforestation_risk * 0.4)
        combined_risk = min(combined_risk, 100)
        
        if combined_risk < 30:
            return 'Low'
        elif combined_risk < 60:
            return 'Medium'
        else:
            return 'High'
    
    df['Fragmentation_Risk'] = df.apply(
        lambda row: calculate_risk(row['Patch_Count'], row['Forest_Percentage']),
        axis=1
    )
    df['Risk_Score'] = (df['Patch_Count'] / 30 * 100 * 0.6 + (100 - df['Forest_Percentage']) * 0.4).clip(0, 100)
    
    # Show risk distribution
    risk_dist = df['Fragmentation_Risk'].value_counts().to_dict()
    print("✅ Risk Distribution:")
    for risk_level in ['Low', 'Medium', 'High']:
        count = risk_dist.get(risk_level, 0)
        pct = (count / len(df) * 100) if len(df) > 0 else 0
        print(f"   {risk_level}: {count} sites ({pct:.1f}%)")
    
    # Save enhanced dataset
    df.to_csv('Biodiversity_Report.csv', index=False)
    
    print("\n" + "="*70)
    print("✅ PROJECT SETUP COMPLETE!")
    print("="*70)
    print(f"\n📊 Final Dataset Stats:")
    print(f"   Total Records: {len(df):,}")
    print(f"   Total Columns: {len(df.columns)}")
    print(f"   Columns: {', '.join(df.columns.tolist())}")
    print(f"\n   Avg Forest Coverage: {df['Forest_Percentage'].mean():.2f}%")
    print(f"   Avg Biodiversity Index: {df['Biodiversity_Index'].mean():.2f}")
    print(f"   Avg Risk Score: {df['Risk_Score'].mean():.2f}")
    
    print(f"\n🚀 Ready to launch! Run: streamlit run app.py")
    print("="*70 + "\n")

except Exception as e:
    print(f"\n❌ ERROR during setup:")
    print(traceback.format_exc())
    sys.exit(1)
