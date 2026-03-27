# Customer Analytics Big Data Pipeline

Team Members:
- Name Radwa Emad 

## Overview
This project processes a raw customer dataset (`wholesale_customers.csv`) through an end-to-end data pipeline running inside a Docker container. The pipeline performs ingestion, preprocessing, analytics, visualization, and clustering.

## Execution Flow
The pipeline is designed so that each Python script automatically calls the subsequent script in the chain:
1. `ingest.py` is called with the raw dataset path. It saves `data_raw.csv` and calls `preprocess.py`.
2. `preprocess.py` cleans the data, scales it, applies PCA, bins continuous columns, saves `data_preprocessed.csv`, and calls `analytics.py`.
3. `analytics.py` generates textual insights (`insight1.txt`, `insight2.txt`, `insight3.txt`) and calls `visualize.py`.
4. `visualize.py` generates 3 meaningful plots saving them to `summary_plot.png` and calls `cluster.py`.
5. `cluster.py` performs K-Means clustering and outputs sample counts to `clusters.txt`.

## How to Run the Pipeline

### 1. Build the Docker Image
Inside the `customer-analytics` directory, run:
```bash
docker build -t bigdata_pipeline .
```

### 2. Run the Docker Container
Start the container interactively in the background (detached):
```bash
docker run -itd --name bigdata_container bigdata_pipeline
```
*(Note: It starts an interactive bash shell as per instructions: `CMD ["/bin/bash"]`)*

### 3. Execute the Pipeline
Run the ingest script inside the running container, passing the raw dataset:
```bash
docker exec bigdata_container python ingest.py wholesale_customers.csv
```

### 4. Extract Results and Cleanup
Run the provided shell script to copy all generated `.csv`, `.txt`, and `.png` files to the local `results/` folder, then stop and remove the container:
```bash
chmod +x summary.sh
./summary.sh bigdata_container
```

## Outputs
After running `summary.sh`, the `results/` folder will contain:
- `data_raw.csv`
- `data_preprocessed.csv`
- `insight1.txt`
- `insight2.txt`
- `insight3.txt`
- `summary_plot.png`
- `clusters.txt`

![Screen Shot of results folder](image.png)
![Screen Shot of generated plots](results/summary_plot.png)

1. GitHub Repository Link: https://github.com/Productivecoding5655/customer-analytics

2. Docker Hub Image Link: https://hub.docker.com/r/productivecoding5655/bigdata_pipeline