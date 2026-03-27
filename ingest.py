import sys
import pandas as pd
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python ingest.py <dataset_path>")
        sys.exit(1)

    dataset_path = sys.argv[1]
    print(f"[ingest.py] Loading dataset from: {dataset_path}")
    
    df = pd.read_csv(dataset_path)
    
    output_path = "data_raw.csv"
    df.to_csv(output_path, index=False)
    print(f"[ingest.py] Saved raw data to {output_path}")
    
    # Call the next script
    print("[ingest.py] Calling preprocess.py...")
    subprocess.run(["python", "preprocess.py", output_path], check=True)

if __name__ == "__main__":
    main()
