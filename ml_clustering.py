import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import numpy as np

print("Loading dataset for Advanced Machine Learning...")
df = pd.read_csv('Biodiversity_Report.csv')

print("="*60)
print("ADVANCED K-MEANS CLUSTERING ANALYSIS")
print("="*60)

# Prepare multiple features for clustering
features = ['Forest_Percentage', 'Patch_Count']
X = df[features].values
X = np.nan_to_num(X, nan=0.0)  # Handle NaN values

# Standardize features for better clustering
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(f"\n Features used for clustering: {features}")
print(f" Total samples: {len(X_scaled)}")

# 1. Train K-Means with 3 clusters
print("\nTraining K-Means Clustering (3 clusters)...")
kmeans = KMeans(n_clusters=3, random_state=42, n_init=20, max_iter=300)
df['Cluster'] = kmeans.fit_predict(X_scaled)

# 2. Interpret clusters based on centers
centers = scaler.inverse_transform(kmeans.cluster_centers_)
print("\n Cluster Centers (original scale):")
for i, center in enumerate(centers):
    print(f"  Cluster {i}: Forest={center[0]:.2f}%, Patches={center[1]:.2f}")

# 3. Map clusters to human-interpretable risk levels
sorted_indices = np.argsort(centers[:, 0])  # Sort by forest percentage

label_mapping = {
    sorted_indices[0]: 'High',      # Low forest = High risk
    sorted_indices[1]: 'Medium',    # Medium forest = Medium risk
    sorted_indices[2]: 'Low'        # High forest = Low risk
}

df['ML_Risk_Category'] = df['Cluster'].map(label_mapping)

# Calculate metrics for each cluster
print("\n Cluster Statistics:")
print("-" * 60)
for cluster_id in sorted(df['Cluster'].unique()):
    cluster_data = df[df['Cluster'] == cluster_id]
    risk_label = label_mapping[cluster_id]
    print(f"\nCluster {cluster_id} ({risk_label} Risk):")
    print(f"   Samples: {len(cluster_data)}")
    print(f"   Avg Forest %: {cluster_data['Forest_Percentage'].mean():.2f}%")
    print(f"   Avg Patches: {cluster_data['Patch_Count'].mean():.2f}")
    print(f"   Forest Range: {cluster_data['Forest_Percentage'].min():.1f}% - {cluster_data['Forest_Percentage'].max():.1f}%")

# Calculate cluster quality metrics
from sklearn.metrics import silhouette_score, davies_bouldin_score

silhouette_avg = silhouette_score(X_scaled, df['Cluster'])
davies_bouldin = davies_bouldin_score(X_scaled, df['Cluster'])

print(f"\nCluster Quality Metrics:")
print(f"   Silhouette Score: {silhouette_avg:.4f} (higher is better, range: -1 to 1)")
print(f"   Davies-Bouldin Index: {davies_bouldin:.4f} (lower is better)")

# Verify consistency with original Risk assessment
consistency = (df['Fragmentation_Risk'] == df['ML_Risk_Category']).sum() / len(df) * 100
print(f"\n🔄 Consistency with Fragmentation_Risk: {consistency:.1f}%")

# Save the enhanced dataset
df = df.drop(columns=['Cluster'])  # Remove temporary cluster ID
df.to_csv('Biodiversity_Report.csv', index=False)

print("\n" + "="*60)
print("SUCCESS! ML Clustering Complete!")
print("="*60)
print(f"Enhanced dataset saved with columns: {list(df.columns)}")
print(f"Ready for advanced analysis and model training!")