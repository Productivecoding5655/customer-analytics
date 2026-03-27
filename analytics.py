import sys
import pandas as pd
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python analytics.py <dataset_path>")
        sys.exit(1)

    dataset_path = sys.argv[1]
    print(f"[analytics.py] Loading preprocessed dataset: {dataset_path}")
    df = pd.read_csv(dataset_path)
    
    insight1 = f"Insight 1: The total number of customers analyzed is {len(df)}. The median total spend across all categories is {df['Total_Spend'].median():.2f}."
    
    # Calculate most common spend category
    most_common_spend = df['Spend_Category'].mode()[0]
    insight2 = f"Insight 2: The most common spend category among customers is '{most_common_spend}'."
    
    # Calculate correlation between Grocery and Detergents_Paper
    corr = df['Grocery'].corr(df['Detergents_Paper'])
    insight3 = f"Insight 3: The correlation between Grocery and Detergents_Paper spending is {corr:.2f}, indicating a strong relationship."

    with open("insight1.txt", "w") as f:
        f.write(insight1 + "\n")
    with open("insight2.txt", "w") as f:
        f.write(insight2 + "\n")
    with open("insight3.txt", "w") as f:
        f.write(insight3 + "\n")

    print("[analytics.py] Generated 3 insights.")
    
    # Call the next script
    print("[analytics.py] Calling visualize.py...")
    subprocess.run(["python", "visualize.py", dataset_path], check=True)

if __name__ == "__main__":
    main()
