import sys
import pandas as pd
from sklearn.cluster import KMeans

def main():
    if len(sys.argv) < 2:
        print("Usage: python cluster.py <dataset_path>")
        sys.exit(1)

    dataset_path = sys.argv[1]
    print(f"[cluster.py] Loading preprocessed dataset: {dataset_path}")
    df = pd.read_csv(dataset_path)
    
    # Apply K-Means clustering on the PCA components
    print("[cluster.py] Applying K-Means clustering (k=3)...")
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(df[['PCA1', 'PCA2']])
    
    # Output the number of samples per cluster
    df['Cluster'] = clusters
    cluster_counts = df['Cluster'].value_counts().sort_index()
    
    with open("clusters.txt", "w") as f:
        f.write("Number of samples per cluster:\n")
        f.write("-" * 30 + "\n")
        for cluster_id, count in cluster_counts.items():
            f.write(f"Cluster {cluster_id}: {count} samples\n")
            
    print("[cluster.py] Saved cluster counts to clusters.txt")
    print("[cluster.py] Pipeline execution finished successfully!")

if __name__ == "__main__":
    main()
