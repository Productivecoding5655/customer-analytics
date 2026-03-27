import sys
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python preprocess.py <dataset_path>")
        sys.exit(1)

    dataset_path = sys.argv[1]
    print(f"[preprocess.py] Loading raw dataset: {dataset_path}")
    df = pd.read_csv(dataset_path)
    
    # 1. Data Cleaning
    print("[preprocess.py] Cleaning data (removing duplicates and handling NaNs)...")
    # Handle duplicates
    initial_len = len(df)
    df.drop_duplicates(inplace=True)
    print(f"  Dropped {initial_len - len(df)} duplicates.")
    
    # Handle missing values
    df.fillna(df.mean(numeric_only=True), inplace=True)
    # Fill remaining object NA just in case (though our dataset has none)
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else 'Unknown')
        
    # 2. Feature Transformation
    print("[preprocess.py] Applying feature transformations...")
    # Encode categorical columns (Channel and Region are categorical integers, convert to string then dummy)
    df['Channel'] = df['Channel'].astype(str)
    df['Region'] = df['Region'].astype(str)
    df = pd.get_dummies(df, columns=['Channel', 'Region'], drop_first=False)
    
    # Scale numeric columns
    numeric_cols = ['Fresh', 'Milk', 'Grocery', 'Frozen', 'Detergents_Paper', 'Delicassen']
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df[numeric_cols])
    scaled_df = pd.DataFrame(scaled_data, columns=[f"{col}_scaled" for col in numeric_cols], index=df.index)
    
    # Combine back
    df = pd.concat([df, scaled_df], axis=1)
    
    # 3. Dimensionality Reduction (PCA)
    print("[preprocess.py] Applying PCA...")
    pca = PCA(n_components=2)
    pca_features = pca.fit_transform(scaled_df)
    df['PCA1'] = pca_features[:, 0]
    df['PCA2'] = pca_features[:, 1]
    
    # 4. Discretization
    print("[preprocess.py] Applying discretization on 'Total_Spend' (sum of all categories)...")
    df['Total_Spend'] = df[numeric_cols].sum(axis=1)
    df['Spend_Category'] = pd.qcut(df['Total_Spend'], q=3, labels=['Low', 'Medium', 'High'])
    
    output_path = "data_preprocessed.csv"
    df.to_csv(output_path, index=False)
    print(f"[preprocess.py] Saved preprocessed data to {output_path}")
    
    # Call the next script
    print("[preprocess.py] Calling analytics.py...")
    subprocess.run(["python", "analytics.py", output_path], check=True)

if __name__ == "__main__":
    main()
