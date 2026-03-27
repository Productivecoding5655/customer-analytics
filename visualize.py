import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python visualize.py <dataset_path>")
        sys.exit(1)

    dataset_path = sys.argv[1]
    print(f"[visualize.py] Loading preprocessed dataset: {dataset_path}")
    df = pd.read_csv(dataset_path)
    
    # Create a figure with 3 subplots
    fig = plt.figure(figsize=(18, 5))
    
    # 1. Histogram of Total_Spend
    ax1 = plt.subplot(1, 3, 1)
    sns.histplot(df['Total_Spend'], bins=30, kde=True, ax=ax1, color='skyblue')
    ax1.set_title('Distribution of Total Spend')
    ax1.set_xlabel('Total Spend')
    ax1.set_ylabel('Frequency')
    
    # 2. Scatter plot (PCA1 vs PCA2) colored by Spend_Category
    ax2 = plt.subplot(1, 3, 2)
    sns.scatterplot(x='PCA1', y='PCA2', hue='Spend_Category', data=df, ax=ax2, palette='viridis', alpha=0.7)
    ax2.set_title('PCA Visualization by Spend Category')
    ax2.set_xlabel('Principal Component 1')
    ax2.set_ylabel('Principal Component 2')
    
    # 3. Correlation Heatmap
    ax3 = plt.subplot(1, 3, 3)
    numeric_cols = ['Fresh', 'Milk', 'Grocery', 'Frozen', 'Detergents_Paper', 'Delicassen']
    corr_matrix = df[numeric_cols].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", ax=ax3, vmin=-1, vmax=1)
    ax3.set_title('Correlation Heatmap')
    
    plt.tight_layout()
    plt.savefig("summary_plot.png", dpi=300)
    print("[visualize.py] Saved visualizations to summary_plot.png")
    
    # Call the next script
    print("[visualize.py] Calling cluster.py...")
    subprocess.run(["python", "cluster.py", dataset_path], check=True)

if __name__ == "__main__":
    main()
